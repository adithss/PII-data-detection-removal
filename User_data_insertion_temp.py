import psycopg2
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError
from fetch_data import fetch_data
from Database_adding import user_insertion
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Initialize a Web API client with the Slack app token
slack_token = os.getenv('SLACK_BOT_TOKEN')
client = WebClient(token=slack_token)

# Fetch user IDs from the logged messages
query = "SELECT * FROM logged_messages"
df = fetch_data(query)
users = df['user_id'].unique().tolist()
print("Fetched users from logged messages:", users)

# Fetch existing user IDs from the database
existing_users_query = "SELECT slack_user_id FROM slackusers"
existing_users_df = fetch_data(existing_users_query)
existing_users = existing_users_df['slack_user_id'].tolist()
print("Existing users in the database:", existing_users)

try:
    for user in users:
        if user not in existing_users:
            try:
                # Call the users.info method using the user ID
                response = client.users_info(user=user)
                user_info = response['user']
                
                # Extract the required information
                user_name = user_info['real_name']
                user_email = user_info['profile']['email']

                # Insert user information into the database
                user_insertion(user, user_name, user_email)

                # Print user information
                print(f"Inserted User - Name: {user_name}, Email: {user_email}")
            except SlackApiError as e:
                print(f"Error fetching user info for user {user}: {e.response['error']}")
        else:
            print(f"User {user} already exists in the database.")
except Exception as e:
    print(f"An error occurred: {e}")
