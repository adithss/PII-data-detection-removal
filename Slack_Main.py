import warnings

warnings.filterwarnings("ignore", message="Although the channels parameter is still supported", category=UserWarning)

'''
This Python script is designed to run a Slack bot that monitors messages for
sensitive information, deletes the original message if sensitive data is detected via a user token,
and sends a notification to the user whose message was redacted.


    - Imports necessary libraries such as logging, os, dotenv, slack_sdk, nlp, and redact.
    - Loads environment variables from a .env file.
    - Sets up Slack tokens for the user, app, and bot.
    - Defines functions to handle messages, notify channels, and process Socket Mode requests.
    - Registers a process function as a listener for Socket Mode request events.
    - Starts the Socket Mode client and enters a loop to keep the bot running.
    - The script listens for events from the Slack workspace, specifically message events. When a message event is received, 
    it checks if the message contains sensitive information using the nlp module. If sensitive information is detected, the original message is deleted,
    and a notification is sent to the user indicating that their message was redacted.


Overall, this script acts as a bot to monitor and handle sensitive information in Slack channels.
'''

import logging
import os
from dotenv import load_dotenv
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError
from slack_sdk.socket_mode import SocketModeClient
from slack_sdk.socket_mode.request import SocketModeRequest
from slack_sdk.socket_mode.response import SocketModeResponse
import nlp
import redact
from pdf_extract import extract_text_and_tables, extract_images_from_pdf
from word_extract import extract_text_from_word
from Image_extraction_tesseract import extract_text_from_image
from word_image_extract import extract_images_from_word
import requests
import tempfile
import time
from pdf_redaction_new import redact_pdf
from Word_redaction import redact_word
import threading
from Database_adding import insert_into_database, upload_file, user_insertion
from face_blur import blurring
import traceback

# Load environment variables from .env file
load_dotenv()

# Set Slack tokens from environment variables
slack_user_token = os.environ['SLACK_USER_TOKEN']
slack_app_token = os.environ['SLACK_APP_TOKEN']
slack_bot_token = os.environ['SLACK_BOT_TOKEN']

# Load environment variables from the .env file
load_dotenv('db.env')

# Retrieve database credentials from environment variables
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
print(DB_NAME)
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

client = WebClient(token=slack_user_token)
socket_mode_client = SocketModeClient(app_token=slack_app_token, web_client=client)
bot_client = WebClient(token=slack_bot_token)


def handle_message(event_data):
    user_id = event_data.get('user')
   
    # Check if the message is sent by the bot itself
    if user_id == bot_user_id or user_id==None:
        logger.info("bot message")

        
    else:
        logger.info("running")
        channel_id = event_data.get('channel')
        message_ts = event_data.get('ts')
        message_text = event_data.get('text')
        message_files = event_data.get('files')
        message_images = event_data.get('attachments')

        logger.info(f"Processing message from user {user_id} in channel {channel_id}: {message_text}")
                
        # Check if message_text is None before processing
        if message_text is not None and nlp.tag_message(message_text):
            logger.info('Sensitive info detected... Processing...')
            try:
                # Delete the original message
                client.chat_delete(channel=channel_id, ts=message_ts)
                logger.info(f"Original message deleted from channel {channel_id}")

                # Notify the channel
                notify_channel(channel_id, user_id, message_text, is_text=True)
                logger.info(f"Notification sent to user {user_id}")
                
                try:
                    print("working")
                    # Create a new thread for database insertion
                    insertion_thread = threading.Thread(target=insert_into_database, args=(message_ts, user_id, channel_id, message_text, None, 'text', True, True))
                    insertion_thread.start() 
                    # Log a message indicating that the message log was inserted into the database
                    logger.info("Message log inserted into the database")

                except Exception as e:
                    # Log any exceptions that occur during insertion
                    logger.error(f"Error inserting message log into the database message_logs2: {e}")

            except SlackApiError as e:
                logger.error(f"Slack API error: {e.response['error']}")
                
            if message_files:
                for file in message_files:
                    file_type = file.get('filetype')
                    file_extension = file.get('name').split('.')[-1]
                    if file_type == 'pdf':
                        handle_pdf(file, user_id, channel_id, message_ts)
                    elif file_type in ['doc', 'docx']:
                        handle_word_document(file, user_id, channel_id, message_ts)
                    elif file_type in ['png', 'jpg', 'jpeg']:
                        handle_image(file, user_id, channel_id, message_ts)
                    elif file_extension in ['txt', 'md', 'py', 'java', 'js', 'rb', 'go', 'cpp', 'c', 'cs', 'php', 'html', 'css', 'xml', 'json', 'yaml', 'yml', 'ts', 'jsx', 'tsx', 'sh', 'bat', 'sql', 'r', 'swift', 'kt', 'scala', 'pl', 'erl', 'ex', 'el', 'hs', 'vhdl', 'verilog', 'makefile', 'cmake', 'gradle', 'pom', 'properties', 'ini', 'config', 'conf', 'toml', 'env', 'asp', 'aspx', 'asm', 'awk', 'bash', 'cbl', 'cgi', 'cls', 'coffee', 'dart', 'ejs', 'f90', 'f95', 'for', 'frm', 'f90', 'f95', 'groovy', 'h', 'hpp', 'hxx', 'idb', 'idl', 'inc', 'jade', 'jsp', 'jsx', 'ksh', 'less', 'lisp', 'log', 'lua', 'm', 'mm', 'm4', 'mak', 'matlab', 'modulemap', 'mxml', 'nim', 'nsh', 'p', 'pas', 'pl', 'pm', 'pde', 'ph', 'pike', 'pro', 'proto', 'pxd', 'pyd', 'r', 'rpy', 'sas', 'sass', 'scss', 'sol', 'styl', 'swift', 'tcl', 'tex', 'vb', 'vbs', 'vhd', 'vhdl', 'vim', 'vue', 'wasm', 'wxs', 'x', 'xhtml', 'xs', 'yacc', 'yaml']:
                        handle_source_code(file, user_id, channel_id, message_ts)
                    else:
                        logger.warning(f"File type {file_type} or extension {file_extension} not supported for processing.")
                        
            logger.info('Sensitive info detected... Processing...')
            
        elif message_text is not None and nlp.tag_code(message_text):
            logger.info('Source code detected... Processing...')
            try:
                # Delete the original message
                client.chat_delete(channel=channel_id, ts=message_ts)
                logger.info(f"Original message deleted from channel {channel_id}")
                notify_channel(channel_id, user_id, message_text, is_code_text=True)
                logger.info(f"Notification sent to user {user_id}")
                print("working2")
                insertion_thread = threading.Thread(target=insert_into_database, args=(message_ts, user_id, channel_id, message_text, None, 'text', True, True))
                insertion_thread.start() 
                
            except SlackApiError as e:
                logger.error(f"Slack API error: {e.response['error']}")
                
            if message_files:
                for file in message_files:
                    file_type = file.get('filetype')
                    file_extension = file.get('name').split('.')[-1]
                    if file_type == 'pdf':
                        handle_pdf(file, user_id, channel_id, message_ts)
                    elif file_type in ['doc', 'docx']:
                        handle_word_document(file, user_id, channel_id, message_ts)
                    elif file_type in ['png', 'jpg', 'jpeg']:
                        handle_image(file, user_id, channel_id, message_ts)
                    elif file_extension in ['txt', 'md', 'py', 'java', 'js', 'rb', 'go', 'cpp', 'c', 'cs', 'php', 'html', 'css', 'xml', 'json', 'yaml', 'yml', 'ts', 'jsx', 'tsx', 'sh', 'bat', 'sql', 'r', 'swift', 'kt', 'scala', 'pl', 'erl', 'ex', 'el', 'hs', 'vhdl', 'verilog', 'makefile', 'cmake', 'gradle', 'pom', 'properties', 'ini', 'config', 'conf', 'toml', 'env', 'asp', 'aspx', 'asm', 'awk', 'bash', 'cbl', 'cgi', 'cls', 'coffee', 'dart', 'ejs', 'f90', 'f95', 'for', 'frm', 'f90', 'f95', 'groovy', 'h', 'hpp', 'hxx', 'idb', 'idl', 'inc', 'jade', 'jsp', 'jsx', 'ksh', 'less', 'lisp', 'log', 'lua', 'm', 'mm', 'm4', 'mak', 'matlab', 'modulemap', 'mxml', 'nim', 'nsh', 'p', 'pas', 'pl', 'pm', 'pde', 'ph', 'pike', 'pro', 'proto', 'pxd', 'pyd', 'r', 'rpy', 'sas', 'sass', 'scss', 'sol', 'styl', 'swift', 'tcl', 'tex', 'vb', 'vbs', 'vhd', 'vhdl', 'vim', 'vue', 'wasm', 'wxs', 'x', 'xhtml', 'xs', 'yacc', 'yaml']:
                        handle_source_code(file, user_id, channel_id, message_ts)
                    else:
                        logger.warning(f"File type {file_type} or extension {file_extension} not supported for processing.")
                
        else:
            
            try: 
                # Create a new thread for database insertion
                logger.info("working3")
                insertion_thread = threading.Thread(target=insert_into_database, args=(message_ts, user_id, channel_id, message_text, None, 'text'))
                insertion_thread.start()
                
                
                # Log a message indicating that the message log was inserted into the database
                logger.info("Message log inserted into the database")

            except Exception as e:
                # Log any exceptions that occur during insertion
                logger.error(f"Error inserting message log into the database message_logs2: {e}")

                
            if message_files:
                for file in message_files:
                    logger.info("loop running..")
                    file_type = file.get('filetype')
                    file_extension = file.get('name').split('.')[-1]
                    if file_type == 'pdf':
                        handle_pdf(file, user_id, channel_id, message_ts)
                    elif file_type in ['doc', 'docx']:
                        handle_word_document(file, user_id, channel_id, message_ts)
                    elif file_type in ['png', 'jpg', 'jpeg']:
                       
                        handle_image(file, user_id, channel_id, message_ts)
                   
                    elif file_extension in ['txt', 'md', 'py', 'java', 'js', 'rb', 'go', 'cpp', 'c', 'cs', 'php', 'html', 'css', 'xml', 'json', 'yaml', 'yml', 'ts', 'jsx', 'tsx', 'sh', 'bat', 'sql', 'r', 'swift', 'kt', 'scala', 'pl', 'erl', 'ex', 'el', 'hs', 'vhdl', 'verilog', 'makefile', 'cmake', 'gradle', 'pom', 'properties', 'ini', 'config', 'conf', 'toml', 'env', 'asp', 'aspx', 'asm', 'awk', 'bash', 'cbl', 'cgi', 'cls', 'coffee', 'dart', 'ejs', 'f90', 'f95', 'for', 'frm', 'f90', 'f95', 'groovy', 'h', 'hpp', 'hxx', 'idb', 'idl', 'inc', 'jade', 'jsp', 'jsx', 'ksh', 'less', 'lisp', 'log', 'lua', 'm', 'mm', 'm4', 'mak', 'matlab', 'modulemap', 'mxml', 'nim', 'nsh', 'p', 'pas', 'pl', 'pm', 'pde', 'ph', 'pike', 'pro', 'proto', 'pxd', 'pyd', 'r', 'rpy', 'sas', 'sass', 'scss', 'sol', 'styl', 'swift', 'tcl', 'tex', 'vb', 'vbs', 'vhd', 'vhdl', 'vim', 'vue', 'wasm', 'wxs', 'x', 'xhtml', 'xs', 'yacc', 'yaml']:
                        handle_source_code(file, user_id, channel_id, message_ts)
                    else:
                        logger.warning(f"File type {file_type} or extension {file_extension} not supported for processing.")
            
                try:
                    # Call the users.info method using the user ID
                    response = client.users_info(user=user_id)
                    user_info = response['user']

                    # Extract the required information
                    user_name = user_info['real_name']
                    user_email = user_info['profile']['email']
                    
                    try:
                        
                        user_thread = threading.Thread(target=user_insertion, args=(user_id, user_name, user_email))
                        user_thread.start() 
                        
                    except Exception as e:
                        print(f'error: {e}')

                except SlackApiError as e:
                    print(f"Error fetching user info: {e.response['error']}")
                

def handle_pdf(file, user_id, channel_id, message_ts):
    file_name = file.get('name')
    file_url = file.get('url_private')
    file_type = file.get('mimetype')
    logger.info(f"Received PDF: {file_name}")

    response = requests.get(file_url, headers={'Authorization': f'Bearer {slack_bot_token}'})
    if response.status_code == 200:
        with tempfile.NamedTemporaryFile(delete=False) as temp_file:
            temp_file.write(response.content)
            temp_file_path = temp_file.name
            temp_dir = tempfile.gettempdir()

        text, tables, document = extract_text_and_tables(temp_file_path)
        images_text = extract_images_from_pdf(temp_file_path, temp_dir)
        logger.info(f"Extracted text from {file_name}: {text}")
        logger.info(f"Extracted tables from {file_name}: {tables}")

        if text is not None and (nlp.tag_message(text) or nlp.tag_message(images_text)):
            logger.info('Sensitive info detected in PDF... Processing...')
            # Redact the PDF
            redacted_pdf_path = tempfile.NamedTemporaryFile(suffix=".pdf").name
            redact_pdf(temp_file_path, redacted_pdf_path)
            logger.info(f"PDF redacted and saved to: {redacted_pdf_path}")
            try:
                client.chat_delete(channel=channel_id, ts=message_ts)
                logger.info(f"Original message deleted from channel {channel_id}")
                notify_channel(channel_id, user_id, text, is_doc=True)
                logger.info(f"Notification sent to user {user_id}")
                
                file_id = upload_file(file_name, temp_file_path, file_type, True, True)
                
                try:
                    print("working4")
                    insertion_thread = threading.Thread(target=insert_into_database, args=(message_ts, user_id, channel_id, '--This is a sensitive PDF : Automated Message--', file_id, file_type, True, True))
                    insertion_thread.start()
                     
                    # Log a message indicating that the message log was inserted into the database
                    logger.info("Message log inserted into the database")

                except Exception as e:
                    # Log any exceptions that occur during insertion
                    logger.error(f"Error inserting message log into the database logged_messages: {e}")

                
                try:
                    # Upload the redacted PDF via the bot
                    with open(redacted_pdf_path, 'rb') as pdf_file:
                        response = bot_client.files_upload_v2(
                            channels=channel_id,
                            file=pdf_file,
                            filename=f"Redacted_{file_name}",
                            title=f"Redacted PDF: {file_name}"
                        )
                        if not response["ok"]:
                            logger.error(f"Failed to upload PDF: {response['error']}")
                        else:
                            logger.info(f"Redacted PDF uploaded to channel {channel_id}")
                            
                except Exception as e:
                    logger.error(f"Error uploading file: {e}")
                                       
            except Exception as e:
                logger.error(f"Error redacting PDF: {e}")
            try:
                os.remove(temp_file_path)
            except Exception:
                traceback.print_exc()
            logger.info(f"Temporary file {temp_file_path} deleted.")
                
        else:
            
            file_id = upload_file(file_name, temp_file_path, file_type)
            print(file_id)
        
            print("working5")    
            insertion_thread = threading.Thread(target=insert_into_database, args=(message_ts, user_id, channel_id, '--This is a PDF : Automated Message--', file_id ,file_type, False, False))
            insertion_thread.start()
                
    else:
        logger.error(f"Failed to download PDF {file_name}. Status code: {response.status_code}")
      
            
def handle_word_document(file, user_id, channel_id, message_ts):
    file_name = file.get('name')
    file_url = file.get('url_private')
    file_type = file.get('mimetype')
    logger.info(f"Received Word document: {file_name}")

    try:
        response = requests.get(file_url, headers={'Authorization': f'Bearer ' + slack_bot_token})
        if response.status_code == 200:
            with tempfile.NamedTemporaryFile(delete=False, suffix=".docx") as temp_file:
                temp_file.write(response.content)
                temp_file_path = temp_file.name
            #redact_word(temp_file_path)
            #Extract text from the Word document
            extracted_text, doc = extract_text_from_word(temp_file_path)
            extract_images_text = extract_images_from_word(temp_file_path)
            text_content = "\n".join(extracted_text)
            logger.info(f"Extracted text from {file_name}: {text_content}")

            if text_content and (nlp.tag_message(text_content) or nlp.tag_message(extract_images_text)):
                logger.info('Sensitive info detected in Word document... Processing...')
                try:
                    # Redact the sensitive information
                    redacted_file_path = temp_file_path.replace(".docx", "_redacted.docx")
                    redact_word(temp_file_path, redacted_file_path)
                    
                    # Delete the original message
                    client.chat_delete(channel=channel_id, ts=message_ts)
                    logger.info(f"Original message deleted from channel {channel_id}")
                    
                    file_id = upload_file(file_name, temp_file_path, file_type, True, True)
                    
                    try:
                        
                        insertion_thread = threading.Thread(target=insert_into_database, args=(message_ts, user_id, channel_id, '--This is a sensitive Word Document : Automated Message--', file_id, file_type, True, True))
                        insertion_thread.start()
                    
                    except Exception as e:
                        # Log any exceptions that occur during insertion
                        logger.error(f"Error inserting message log into the database message_logs2: {e}")
                    
                    # Notify the channel and send the redacted document
                    notify_channel(channel_id, user_id, redacted_file_path, is_doc=True)
                    logger.info(f"Notification sent to user {user_id}")
                    
                    # Send the redacted document
                    try:
                        with open(redacted_file_path, 'rb') as word_file:
                            response = bot_client.files_upload_v2(
                                channels=channel_id,
                                file=word_file,
                                filename=f"Redacted_{file_name}",
                                initial_comment="Redacted Word File"
                            )
                            if not response["ok"]:
                                logger.error(f"Failed to upload Word Doc: {response['error']}")
                            else:
                                logger.info(f"File uploaded to channel {channel_id}")
                    except Exception as e:
                        logger.error(f"Error uploading file: {e}")
                    
                except SlackApiError as e:
                    logger.error(f"Slack API error: {e.response['error']}")
                finally:
                    try:
                        os.remove(redacted_file_path)
                    except Exception as e:
                        print(e)
                    logger.info(f"Redacted file {redacted_file_path} deleted.")
            
            else:
                
                file_id = upload_file(file_name, temp_file_path, file_type)
                
                try:
                    
                    insertion_thread = threading.Thread(target=insert_into_database, args=(message_ts, user_id, channel_id, '--This is a Word Document : Automated Message--', file_id , file_type, False, False))
                    insertion_thread.start()
                
                except Exception as e:
                    # Log any exceptions that occur during insertion
                    logger.error(f"Error inserting message log into the database message_logs2: {e}")
            try:    
                os.remove(temp_file_path)
            except Exception as e:
                print(e,"*****")
            logger.info(f"Temporary file {temp_file_path} deleted.")
            
        else:
            logger.error(f"Failed to download Word document {file_name}. Status code: {response.status_code}")

    except Exception as e:
        logger.error(f"Error processing Word document: {e}")



def handle_image(image, user_id, channel_id, message_ts):
    
    image_name = image.get('name')
    image_url = image.get('url_private')
    image_type = image.get('mimetype')
    logger.info(f"Received image: {image_url} (type: {image_type})")

    response = requests.get(image_url, headers={'Authorization': f'Bearer {slack_bot_token}'})
    if response.status_code == 200:
        with tempfile.NamedTemporaryFile(delete=False) as temp_file:
            temp_file.write(response.content)
            temp_file_path = temp_file.name
        
        # Extract text from the image
        text = extract_text_from_image(temp_file_path)  # Corrected variable name
        logger.info(f"Extracted text from image: {text}")

        # Check if sensitive information is detected in the extracted text
        #text is not None and nlp.tag_message(text)
        if text is not None and nlp.tag_message(text):
            logger.info('Sensitive info detected in image... Processing...')
            try:
                # Delete the original message containing the sensitive image
                client.chat_delete(channel=channel_id, ts=message_ts)
                logger.info(f"Original message deleted from channel {channel_id}")
                
                image_id = upload_file(image_name, temp_file_path, image_type, True, True)
                
                try:
                    print("working8")
                    insertion_thread = threading.Thread(target=insert_into_database, args=(message_ts, user_id, channel_id, '--This is a sensitive Image : Automated Message--', image_id, image_type, True, True))
                    insertion_thread.start()
                
                except Exception as e:
                    # Log any exceptions that occur during insertion
                    logger.error(f"Error inserting message log into the database message_logs2: {e}")
                    
                # Notify the channel about the detection of sensitive information
                notify_channel(channel_id, user_id, text, is_image=True)
                logger.info(f"Notification sent to user {user_id}")
                
            except SlackApiError as e:
                logger.error(f"Slack API error: {e.response['error']}")
                
        else:
            blurcheck= blurring(temp_file_path)
            result=False

            #blurring face 
            if blurcheck is not None:
                client.chat_delete(channel=channel_id, ts=message_ts)
                logger.info(f"Original message deleted from channel {channel_id}")
                
                logger.info(f"Notification sent to user {user_id}")
                result=True
                # Send the redacted document
                try:
                    response = bot_client.files_upload_v2(
                                    channel=channel_id,
                                    file="blurred-face.jpg",
                                    filename=f"Redacted_{'.jpg'}",
                                    initial_comment="Redacted image File"
                                )
                    if not response["ok"]:
                        logger.error(f"Failed to upload Word Doc: {response['error']}")
                    else:
                        logger.info(f"File uploaded to channel {channel_id}")
                except Exception as e:
                    logger.error(f"Error uploading file: {e}")
                
            image_id = upload_file(image_name, temp_file_path, image_type,result,result)
                
            try:
                print("working9")
                insertion_thread = threading.Thread(target=insert_into_database, args=(message_ts, user_id, channel_id, '--This is an Image : Automated Message--', image_id, image_type, result, result))
                insertion_thread.start()
            
            except Exception as e:
                # Log any exceptions that occur during insertion
                logger.error(f"Error inserting message log into the database Logged_Messages: {e}")

        # Remove the temporary file
        os.remove(temp_file_path)
        logger.info(f"Temporary file {temp_file_path} deleted.")
    else:
        logger.error(f"Failed to download image. Status code: {response.status_code}")


def handle_source_code(file, user_id, channel_id, message_ts):
    try:
        file_id = file.get('id')
        file_name = file.get('name')
        logger.info(f"Handling source code file {file_id} ({file_name})")

        # Download source code file content
        response = requests.get(file.get('url_private'), headers={'Authorization': f'Bearer {slack_bot_token}'})
        if response.status_code == 200:
                
            source_code_content = response.content.decode('utf-8')

            # Check for sensitive information in source code content
            if nlp.tag_code(source_code_content):
                logger.info(f"Sensitive info detected in source code file {file_id} ({file_name})... Redacting...")

                # Redact sensitive information by replacing with 'X's
                redacted_content = redact.redact(source_code_content)

                # Delete the original source code message
                client.chat_delete(channel=channel_id, ts=message_ts)
                logger.info(f"Original message deleted from channel {channel_id}")

                # Notify the user about redaction
                notify_channel(channel_id, user_id, 'source_code_content', is_code=True)
                logger.info(f"Notification sent to user {user_id}")
                
                with tempfile.NamedTemporaryFile(delete=False) as temp_file:
                    temp_file.write(response.content)
                    temp_file_path = temp_file.name
                
                
                try:
                    file_type=file_name.split('.')[-1]
                    file_type
                    file_id = upload_file(file_name, temp_file_path, file_type, True, True)
                
                except Exception as e:
                    logger.error(f'Can\'t insert into file database {e}')
                     
                try:
                    print("working10")
                    insertion_thread = threading.Thread(target=insert_into_database, args=(message_ts, user_id, channel_id, '--This is Confidential Source Code File--', file_id, file_type, True, True))
                    insertion_thread.start()
                    
                    os.remove(temp_file_path)
                    logger.info(f"Temporary file {temp_file_path} deleted.")
                
                except Exception as e:
                    # Log any exceptions that occur during insertion
                    logger.error(f"Error inserting message log into the database message_logs2: {e}")
                
            else:
                logger.info(f"No sensitive info detected in source code file {file_id} ({file_name})")
                
                with tempfile.NamedTemporaryFile(delete=False) as temp_file:
                    temp_file.write(response.content)
                    temp_file_path = temp_file.name
                
                
                try:
                    file_type=file_name.split('.')[-1]
                    file_type
                    file_id = upload_file(file_name, temp_file_path, file_type, True, True)
                
                except Exception as e:
                    logger.error(f'Can\'t insert into file database {e}')
                     
                try:
                    print("working11")
                    insertion_thread = threading.Thread(target=insert_into_database, args=(message_ts, user_id, channel_id, '--This is a Source Code File--', file_id, file_type, False, False))
                    insertion_thread.start()
                    
                    os.remove(temp_file_path)
                    logger.info(f"Temporary file {temp_file_path} deleted.")
                
                except Exception as e:
                    # Log any exceptions that occur during insertion
                    logger.error(f"Error inserting message log into the database Logged_Messages: {e}")

            # # Delete the original source code file
            # client.files_delete(file=file_id)
            # logger.info(f"Source code file {file_id} deleted from channel {channel_id}")

        else:
            logger.error(f"Failed to download source code file {file_id} ({file_name}). Status code: {response.status_code}")

    except SlackApiError as e:
        logger.error(f"Slack API error: {e.response['error']}")
    except Exception as e:
        logger.error(f"Error handling source code file: {e}")
        

def notify_channel(channel_id, user_id, message_text, is_text=False, is_doc=False, is_image=False, is_code=False, is_code_text=False):
    """Notify the channel that the user's message was redacted due to sensitive information."""
    try:
        if not channel_id.startswith('D'):  # Check if channel is not a DM channel
            if is_text:
                redacted_message = redact.redact(message_text)
                notification_text = f"Hi <@{user_id}>, your message containing sensitive information has been deleted and has been redacted to \"{redacted_message}\""
                bot_client.chat_postMessage(channel=channel_id, text=notification_text)
                logger.info(f"Notification sent in channel {channel_id} for user {user_id}")
            elif is_doc:
                notification_text = f"Hi <@{user_id}>, your Document containing sensitive information has been deleted."
                bot_client.chat_postMessage(channel=channel_id, text=notification_text)
                logger.info(f"Notification sent in channel {channel_id} for user {user_id}")
            elif is_image:
                notification_text = f"Hi <@{user_id}>, your Image containing sensitive information has been deleted."
                bot_client.chat_postMessage(channel=channel_id, text=notification_text)
                logger.info(f"Notification sent in channel {channel_id} for user {user_id}")
            elif is_code:
                notification_text = f"Hi <@{user_id}>, your source code file has been deleted."
                bot_client.chat_postMessage(channel=channel_id, text=notification_text)
                logger.info(f"Notification sent in channel {channel_id} for user {user_id}")
            elif is_code_text:
                notification_text = f"Hi <@{user_id}>, your message containing Source code has been deleted."
                bot_client.chat_postMessage(channel=channel_id, text=notification_text)
                logger.info(f"Notification sent in channel {channel_id} for user {user_id}")
                
    except SlackApiError as e:
        logger.error(f"Error sending notification in channel {channel_id} for user {user_id}: {e.response['error']}")


def process(client: SocketModeClient, req: SocketModeRequest):
    if req.type == "events_api" and req.payload['event']['type'] == 'message':
       
        event_data = req.payload['event']
        handle_message(event_data)
        response = SocketModeResponse(envelope_id=req.envelope_id)
        client.send_socket_mode_response(response)
    else:
        logger.info(f"Received non-message event: {req.payload}")


socket_mode_client.socket_mode_request_listeners.append(process)


if __name__ == '__main__':
    logger.info("Bot is starting...")

    # Fetch bot's user ID
    try:
        auth_response = bot_client.auth_test()
        bot_user_id = auth_response['user_id']
        logger.info(f"Bot user ID is {bot_user_id}")
    except SlackApiError as e:
        logger.error(f"Error fetching bot user ID: {e.response['error']}")
        exit(1)

    socket_mode_client.connect()
    logger.info("Bot is running...")

    while True:
        time.sleep(1)
