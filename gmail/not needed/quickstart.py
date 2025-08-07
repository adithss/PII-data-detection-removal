from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
import base64
import os

# Define the scopes for accessing Gmail API
SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']

def authenticate():
    flow = InstalledAppFlow.from_client_secrets_file(
        'gmail/credentials.json', SCOPES)
    credentials = flow.run_local_server(port=0)
    return credentials

def get_email_body(msg):
    if 'payload' in msg:
        payload = msg['payload']
        if 'parts' in payload:
            for part in payload['parts']:
                if part['mimeType'] == 'text/plain':
                    return base64.urlsafe_b64decode(part['body']['data']).decode('utf-8')
                elif part['mimeType'] == 'text/html':
                    return base64.urlsafe_b64decode(part['body']['data']).decode('utf-8')
                elif part['mimeType']=='application/pdf':
                    
                    attachment_data = base64.urlsafe_b64decode(part['body']['data'])
                    print('PDF DATA')
                    return base64.urlsafe_b64decode(part['body']['data'])
        elif 'body' in payload and 'data' in payload['body']:
            return base64.urlsafe_b64decode(payload['body']['data']).decode('utf-8')
    return None

def main():
    credentials = authenticate()
    service = build('gmail', 'v1', credentials=credentials)

    # Example: List messages
    results = service.users().messages().list(userId='me').execute()
    messages = results.get('messages', [])

    if messages:
        for message in messages:
            msg = service.users().messages().get(userId='me', id=message['id']).execute()
            headers = msg['payload']['headers']
            subject = next((header['value'] for header in headers if header['name'] == 'Subject'), 'No Subject')
            body = get_email_body(msg)  # Use the get_email_body function here
            print(f"Subject: {subject}")
            print(f"Body: {body}")

if __name__ == '__main__':
    main()
