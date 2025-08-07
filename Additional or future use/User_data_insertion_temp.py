import psycopg2
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError
from fetch_data import fetch_data
from Database_adding import user_insertion
from dotenv import load_dotenv
import os

# Initialize a Web API client
client = WebClient(token="xoxb-7168650116786-7174687813029-9FYx42c8VOKRmSu1AnsRwgnF")


query = "SELECT * FROM logged_messages"
df = fetch_data(query)
users = df['user_id'].unique().tolist()
users = list(users[:-1])

try:
    for user in users:
        # Call the users.info method using the user ID
        response = client.users_info(user=user)
        user_info = response['user']

        # Extract the required information
        user_name = user_info['real_name']
        user_email = user_info['profile']['email']
        
        user_insertion(user, user_name, user_email)

        print(f"User Name: {user_name}")
        print(f"User Email: {user_email}")

except SlackApiError as e:
    print(f"Error fetching user info: {e.response['error']}")
