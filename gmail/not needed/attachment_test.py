import base64
import os
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import nlp
from Image_extraction_tesseract import extract_text_from_image
from pdf_extract import extract_text_pymupdf
from word_extract import extract_text_from_word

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
    flow = InstalledAppFlow.from_client_secrets_file('gmail/credentials.json', SCOPES)
    credentials = flow.run_local_server(port=0)
    return credentials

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

        elif 'body' in payload and 'data' in payload['body']:
            return base64.urlsafe_b64decode(payload['body']['data']).decode('utf-8')
    return None

def trash_message(service, email_id):
    """Move the email with the given ID to trash."""
    service.users().messages().trash(userId='me', id=email_id).execute()
    print(f'Email with ID {email_id} has been moved to trash.')

def main():
    credentials = authenticate()
    service = build('gmail', 'v1', credentials=credentials)

    # Example: List messages
    results = service.users().messages().list(userId='me').execute()
    messages = results.get('messages', [])

    count = 0

    if messages:
        for message in messages:
            msg = service.users().messages().get(userId='me', id=message['id']).execute()
            headers = msg['payload']['headers']
            subject = next((header['value'] for header in headers if header['name'] == 'Subject'), 'No Subject')
            print()
            print('-----')
            print(f'Message Id {message["id"]}')
            print(f"Subject: {subject}")
            trash_message(service, message['id'])
            body = get_email_body(service, msg)
            count += 1

            if count == 10:
                break

if __name__ == '__main__':
    main()
