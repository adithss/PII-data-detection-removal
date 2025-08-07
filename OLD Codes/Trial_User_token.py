import os
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError
from slack_sdk.web import WebClient as WebClientEvents
import nlp  # Import your NLP module for PII detection
import redact

# Initialize WebClient with your bot token
client = WebClient(token='xoxp-7168650116786-7154091973527-7177479538435-b93ea60d8b27551eeb8f26b5d3511df8')
# Initialize WebClientEvents with your user token
client_events = WebClientEvents(token='xoxp-7168650116786-7154091973527-7177479538435-b93ea60d8b27551eeb8f26b5d3511df8')

# Function to check if the message contains sensitive information using NLP
def contains_sensitive_info(message_text):
    # Call your NLP model to detect sensitive information
    sensitive_data = nlp.tag_message(message_text)
    # Assuming detect_pii returns True if sensitive data is found, False otherwise
    return sensitive_data

# Function to delete a message
def delete_message(channel_id, message_ts):
    try:
        client.chat_delete(channel=channel_id, ts=message_ts)
        print("Message deleted successfully.")
    except SlackApiError as e:
        # Handle any errors that occur during the API call
        print("Error:", e.response['error'])

# Function to handle message events
def handle_message_event(event_data):
    # Extract necessary information from the event
    channel_id = event_data['channel']
    message_ts = event_data['ts']
    user_id = event_data['user']
    message_text = event_data.get('text', '')

    # Check if the message contains sensitive information using NLP
    if contains_sensitive_info(message_text):
        # Delete the message if it contains sensitive information
        delete_message(channel_id, message_ts)
    else:
        print("Message does not contain sensitive information.")

# Define the user ID to listen for messages from
user_id = 'U074J2PUMFH'  # Replace with the ID of the user you want to intercept messages from

# Start listening for message events
try:
    response = client_events.conversations_open(users=user_id)
    dm_channel_id = response["channel"]["id"]
    print("Listening for messages from user", user_id)
    while True:
        events = client_events.conversations_history(channel=dm_channel_id)
        for event in events['messages']:
            if 'bot_id' not in event:  # Ignore messages from bots
                handle_message_event(event)
except SlackApiError as e:
    # Handle any errors that occur during the API call
    print("Error:", e.response['error'])


