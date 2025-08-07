import base64
import os
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import nlp
from Image_extraction_tesseract import extract_text_from_image
from pdf_extract import extract_text_pymupdf, extract_text_and_tables, extract_images_from_pdf
from word_extract import extract_text_from_word
from word_image_extract import extract_images_from_word

# Define the scopes for accessing Gmail API
SCOPES = ['https://www.googleapis.com/auth/gmail.modify']

mimetypes = [
    'application/pdf',  # PDF file
    'application/vnd.ms-excel',  # Microsoft Excel .xls
    'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',  # Microsoft Excel .xlsx
    'application/vnd.oasis.opendocument.spreadsheet',  # OpenDocument Spreadsheet .ods
    'text/csv',  # CSV - Comma-separated values
    'application/msword',  # Microsoft Word .doc
    'application/vnd.openxmlformats-officedocument.wordprocessingml.document',  # Microsoft Word .docx
    'application/vnd.oasis.opendocument.text',  # OpenDocument Text .odt
    'application/rtf',  # Rich Text Format .rtf
    'text/x-python',  # Python file .py
    'application/x-python-code',
    'text/x-java-source,java',  # Java file .java
    'text/plain',
    'image/jpeg',  # JPEG image
    'image/png',  # PNG image
    'image/gif',  # GIF image
    'image/bmp',# General source code file
]


def authenticate():
    flow = InstalledAppFlow.from_client_secrets_file(
        'gmail/credentials.json', SCOPES)
    credentials = flow.run_local_server(port=0)
    return credentials


def save_attachment(service, msg, part):
    
    path = 'gmail/attachments'
    
    if not os.path.exists(path):
        os.makedirs(path)
    
    attachment_id = part['body'].get('attachmentId')
    if attachment_id:
        attachment = service.users().messages().attachments().get(
            userId='me', messageId=msg['id'], id=attachment_id).execute()
        attachment_data = base64.urlsafe_b64decode(attachment['data'])
        filename = part.get('filename', 'attachment')
        filepath = os.path.join(path, filename)
        print(filepath)
        
        with open(filepath, 'wb') as f:
            f.write(attachment_data)
        print(f"Saved attachment to {filepath}")
        
        try:
            if filepath.split('.')[-1] == 'pdf':
                text,tables,doc = extract_text_and_tables(filepath)
                img_text = extract_images_from_pdf(filepath, path)
                detect_PII(service, msg['id'],text)
                detect_PII(service, msg['id'],img_text)
            elif filepath.split('.')[-1] == 'docx':
                text, doc = extract_text_from_word(filepath)
                img = extract_images_from_word(filepath)
                text_content = "\n".join(text)
                detect_PII(service, msg['id'],text_content)
                detect_PII(service, msg['id'],img)
            elif filepath.split('.')[-1] in ['jpg','jpeg','png']:
                text = extract_text_from_image(filepath)
                detect_PII(service, msg['id'],text)
                
        except Exception as e:
            print(f'EXCEPTION {e}')
            
        
        for file in os.listdir(path):
            filepath= os.path.join(path, file)
            os.remove(filepath)
            print(f'deleted {file}')
            
        
        
def get_email_body(service, msg):
    if 'payload' in msg:
        payload = msg['payload']
        if 'parts' in payload:
            for part in payload['parts']:
                mime_type = part['mimeType']
                body_part = part['body']

                # Handle text/plain and text/html parts
                if mime_type == 'text/plain' and 'data' in body_part:
                    return base64.urlsafe_b64decode(body_part['data']).decode('utf-8')
                elif mime_type == 'text/html' and 'data' in body_part:
                    
                    return base64.urlsafe_b64decode(body_part['data']).decode('utf-8')

                # Handle inline images (within the HTML body)
                elif mime_type.split('/')[0] == 'image':
                    # try:
                    #     save_inline_image(service, msg, part)
                    # except Exception as e:
                    #     print(f'EXCEPTION: {e}')
                    
                    try:
                        save_attachment(service, msg, part)
                    except Exception as e:
                        print(f'EXCEPTION: {e}')

                # Handle attachments with attachmentId
                elif mime_type in mimetypes or mime_type.startswith('image/') or mime_type.endswith('.py'):
                    save_attachment(service, msg, part)

        elif 'body' in payload and 'data' in payload['body']:
            return base64.urlsafe_b64decode(payload['body']['data']).decode('utf-8')
    return None

def detect_PII(service, id, text):
        if nlp.tag_message(text):
            trash_message(service, id)
            print('Sensitive Attachment')
        else:
            print('Not sensitive')
            
def trash_message(service, email_id):
    """Move the email with the given ID to trash."""
    service.users().messages().trash(userId='me', id=email_id).execute()
    print(f'Email with ID {email_id} has been moved to trash.')
            
def delete_message(service, email_id):
    """Delete the email with the given ID."""
    service.users().messages().delete(userId='me', id=email_id).execute()
    print(f'Email with ID {email_id} has been deleted.')


def save_inline_image(service, msg, part, attachments_dir='gmail/attachments'):
    pass
    # if 'body' in part and 'data' in part['body']:
        
    #     attachment_data = base64.urlsafe_b64decode(part['body']['data'])
    #     print('Found Inline Image')
    #     filename = part.get('filename', 'inline_image')  # Default filename
    #     if part['mimeType'].startswith('image/'):
    #         # Append appropriate file extension based on MIME type
    #         filename += '.' + part['mimeType'].split('/')[1]
    #     else:
    #         filename += '.jpg'  # Fallback to .jpg if MIME type is not clearly specified
        
    #     filepath = os.path.join(attachments_dir, filename)
        
    #     with open(filepath, 'wb') as f:
    #         f.write(attachment_data)
        
    #     print(f"Saved inline image to {filepath}")
    # else:
    #     print("No inline image found in part.")

def main():
    credentials = authenticate()
    service = build('gmail', 'v1', credentials=credentials)
    
        
    message_id=set()
    # Example: List messages
   

    while(1):
        
        results = service.users().messages().list(userId='me').execute()
        messages = results.get('messages', [])

        try:
            
            if messages:
                for message in messages:
                    msg = service.users().messages().get(userId='me', id=message['id']).execute()
                    if message['id'] not in message_id:
                        headers = msg['payload']['headers']
                        subject = next((header['value'] for header in headers if header['name'] == 'Subject'), 'No Subject')
                        print()
                        print('-----')
                        print(f'Message Id {message['id']}')
                        print(f"Subject: {subject}")
                        body = get_email_body(service, msg)
                        message_id.add(message['id'])
                        
        except Exception as e:
            print({e})  
            
if __name__ == '__main__':
    main()