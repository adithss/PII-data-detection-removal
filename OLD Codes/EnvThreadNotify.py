import logging
import os
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError
from slack_sdk.socket_mode import SocketModeClient
from slack_sdk.socket_mode.request import SocketModeRequest
from slack_sdk.socket_mode.response import SocketModeResponse
from dotenv import load_dotenv
import nlp
import redact

# Load environment variables from slackenvvars.env file
load_dotenv()

slack_bot_token = os.getenv('SLACK_BOT_TOKEN')
slack_app_token = os.getenv('SLACK_APP_TOKEN')

if not slack_bot_token or not slack_app_token:
    raise ValueError("Slack bot token and app token must be set in the environment variables.")

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

client = WebClient(token=slack_bot_token)
socket_mode_client = SocketModeClient(app_token=slack_app_token, web_client=client)

def handle_message(event_data):
    channel_id = event_data.get('channel')
    message_ts = event_data.get('ts')
    user_id = event_data.get('user')
    message_text = event_data.get('text')

    if not channel_id or not message_ts or not message_text or user_id == get_bot_user_id():
        logger.info("Ignoring bot's own message or incomplete event data")
        return

    logger.info(f"Processing message from user {user_id} in channel {channel_id}: {message_text}")

    if nlp.tag_message(message_text):
        logger.info('Sensitive info detected... Processing...')
        try:
            redacted_message = redact.redact(message_text)
            send_direct_message(user_id, redacted_message)
            notify_channel(channel_id, user_id, message_ts)
            logger.info(f"Redacted message sent to user {user_id}")
        except SlackApiError as e:
            logger.error(f"Slack API error: {e.response['error']}")

def get_bot_user_id():
    try:
        auth_test_response = client.auth_test()
        return auth_test_response["user_id"]
    except SlackApiError as e:
        logger.error(f"Error fetching bot user ID: {e.response['error']}")
        return None

def send_direct_message(user_id, message_text):
    """Send a direct message to the user with the redacted message."""
    try:
        redacted_message = redact.redact(message_text)
        response = client.conversations_open(users=user_id)
        dm_channel_id = response["channel"]["id"]
        client.chat_postMessage(channel=dm_channel_id, text=f"You are kindly requested to delete the message: \" {redacted_message} \" containing sensitive information.")
        logger.info(f"Direct message sent to user {user_id}")
    except SlackApiError as e:
        logger.error(f"Error sending direct message to user {user_id}: {e.response['error']}")

def notify_channel(channel_id, user_id, thread_ts):
    """Notify the channel that the user's message was redacted due to sensitive information."""
    try:
        if not channel_id.startswith('D'):  # Check if channel is not a DM channel
            notification_text = f"Hi <@{user_id}>, please check your DM for further action on the message."
            client.chat_postMessage(channel=channel_id, text=notification_text, thread_ts=thread_ts)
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
    try:
        socket_mode_client.connect()
        logger.info("Bot is running...")
    except SlackApiError as e:
        logger.error(f"Failed to connect to Slack: {e.response['error']}")

    import time
    while True:
        time.sleep(1)
