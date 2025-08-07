from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

# Define the scopes for accessing Gmail API
SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']

def authenticate():
    flow = InstalledAppFlow.from_client_secrets_file(
        'gmail/credentials.json', SCOPES)
    credentials = flow.run_local_server(port=0)
    print('done')
    return credentials

def get_message(service, user_id, message_id):
    try:
        msg = service.users().messages().get(userId=user_id, id=message_id).execute()
        headers = msg['payload']['headers']
        subject = next((header['value'] for header in headers if header['name'] == 'Subject'), 'No Subject')
        print(f"Subject: {subject}")
    except Exception as e:
        print(f"An error occurred: {e}")

def main():
    credentials = authenticate()
    service = build('gmail', 'v1', credentials=credentials)

    # Example: List messages
    results = service.users().messages().list(userId='me').execute()
    messages = results.get('messages', [])

    if messages:
        for message in messages:
            get_message(service, 'me', message['id'])

if __name__ == '__main__':
    main()
