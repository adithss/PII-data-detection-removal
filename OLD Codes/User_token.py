from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError
import nlp  # Import your NLP module for PII detection
import redact

# Initialize WebClient with your bot token
client = WebClient(token='xoxp-7168650116786-7154091973527-7177479538435-b93ea60d8b27551eeb8f26b5d3511df8')

# Function to check if the message contains sensitive information using NLP
def contains_sensitive_info(message_text):
    # Call your NLP model to detect sensitive information
    sensitive_data = nlp.tag_message(message_text)
    # Assuming detect_pii returns True if sensitive data is found, False otherwise
    return sensitive_data

# Function to send a message and delete it if it contains sensitive information
def send_and_delete_message(channel_id, message_text):
    try:
        # Send the message
        response = client.chat_postMessage(channel=channel_id, text=message_text)
        print("Message sent successfully:", response)

        # Check if the message contains sensitive information using NLP
        if contains_sensitive_info(message_text):
            # Delete the message immediately after sending it
            client.chat_delete(channel=channel_id, ts=response['ts'])
            print("Sensitive message deleted successfully.")
            print('masked message')
            # Redact the message text
            redacted_message = redact.redact(message_text)
            # Update message_text to contain the redacted text
            message_text = redacted_message
            # Send the redacted message
            response = client.chat_postMessage(channel=channel_id, text=redacted_message)
        else:
            print("Message does not contain sensitive information.")
    except SlackApiError as e:
        # Handle any errors that occur during the API call
        print("Error:", e.response['error'])

# Define the channel ID and message text
channel_id = 'C075JLBHF4J'  # Replace with the ID of the channel you want to send the message to
message_text = '8399 8433 9343 is my aadhar no'

# Send and potentially delete the message
send_and_delete_message(channel_id, message_text)

