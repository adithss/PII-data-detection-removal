# from slack import dbshift
#print(dbshift())
from flask import Flask, session

app = Flask(__name__)

# Function to perform background task
def perform_background_task():
    with app.test_request_context():
        # Access session data within simulated request context
        user = session.get('user')
        print(f"User: {user}")

# Example call to background task function
perform_background_task()