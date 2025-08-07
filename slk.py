from flask import Flask, render_template, redirect, request, session, url_for, send_file, Response
import os
from dotenv import load_dotenv
import psycopg2
import io
from slack_sdk import WebClient
import msal
import logging
from flask_cors import CORS

# Load environment variables for Microsoft SSO
load_dotenv('ms.env')
load_dotenv()

# Load environment variables for Google SSO
load_dotenv('db.env')

# Set Slack tokens from environment variables
slack_bot_token = os.getenv('SLACK_BOT_TOKEN')
client = WebClient(token=slack_bot_token)

app = Flask(__name__)
app.secret_key = os.urandom(24)
CORS(app)

# Logging configuration
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Microsoft SSO Configuration
CLIENT_ID_MS = os.getenv('CLIENT_ID')
CLIENT_SECRET_MS = os.getenv('CLIENT_SECRET')
AUTHORITY_MS = os.getenv('AUTHORITY', 'https://login.microsoftonline.com/common')
REDIRECT_PATH_MS = os.getenv('REDIRECT_PATH')
SCOPE_MS = os.getenv('SCOPE', 'User.Read').split() if os.getenv('SCOPE') else ['User.Read']

# Ensure the AUTHORITY_MS is correctly formatted
if not AUTHORITY_MS.startswith('https://'):
    raise ValueError("AUTHORITY_MS should start with 'https://'")
if not AUTHORITY_MS.endswith('/common'):
    AUTHORITY_MS += '/common'

# Configure MSAL for Microsoft SSO
msal_app = msal.ConfidentialClientApplication(
    CLIENT_ID_MS,
    authority=AUTHORITY_MS,
    client_credential=CLIENT_SECRET_MS,
    token_cache=None
)

# Google SSO Configuration
CLIENT_ID_GOOGLE = os.getenv('CLIENT_ID_GOOGLE')
CLIENT_SECRET_GOOGLE = os.getenv('CLIENT_SECRET_GOOGLE')
REDIRECT_URI_GOOGLE = os.getenv('REDIRECT_URI_GOOGLE')
SCOPE_GOOGLE = ['openid', 'profile', 'email']

# Ensure the REDIRECT_URI_GOOGLE is set
if not REDIRECT_URI_GOOGLE:
    raise ValueError("REDIRECT_URI_GOOGLE environment variable is not set.")

# Example route for rendering the login page
@app.route('/')
def index():
    return render_template('admin_portal.html')

# Microsoft SSO routes
@app.route('/login/ms')
def login_ms():
    login_url_ms = msal_app.get_authorization_request_url(
        scopes=SCOPE_MS,
        redirect_uri=url_for('authorized_ms', _external=True)
    )
    return redirect(login_url_ms)

@app.route('/authorized/ms')
def authorized_ms():
    token = _get_token_ms()
    if token:
        session['user'] = _get_user_info_ms(token)
        return redirect(url_for('profile'))
    return 'Login failed'

def _get_token_ms():
    if request.args.get('code'):
        result = msal_app.acquire_token_by_authorization_code(
            request.args['code'],
            scopes=SCOPE_MS,
            redirect_uri=url_for('authorized_ms', _external=True)
        )
        return result.get('access_token', None)

@app.route('/profile')
def profile():
    user = session.get('user')
    if user:
        return render_template('profile.html', user=user)
    else:
        return 'User not authenticated'

# Google SSO routes
@app.route('/login/google')
def login_google():
    google_auth_url = f"https://accounts.google.com/o/oauth2/v2/auth?response_type=code&client_id={CLIENT_ID_GOOGLE}&redirect_uri={REDIRECT_URI_GOOGLE}&scope={' '.join(SCOPE_GOOGLE)}"
    return redirect(google_auth_url)

@app.route('/authorized/google')
def authorized_google():
    token = _get_token_google()
    if token:
        session['user'] = _get_user_info_google(token)
        return redirect(url_for('profile'))
    return 'Login failed'

def _get_token_google():
    if request.args.get('code'):
        code = request.args['code']
        token_endpoint = 'https://oauth2.googleapis.com/token'
        token_params = {
            'code': code,
            'client_id': CLIENT_ID_GOOGLE,
            'client_secret': CLIENT_SECRET_GOOGLE,
            'redirect_uri': REDIRECT_URI_GOOGLE,
            'grant_type': 'authorization_code'
        }
        response = requests.post(token_endpoint, data=token_params)
        token_json = response.json()
        return token_json.get('access_token', None)

def _get_user_info_google(access_token):
    user_endpoint = 'https://www.googleapis.com/oauth2/v1/userinfo'
    headers = {'Authorization': f'Bearer {access_token}'}
    response = requests.get(user_endpoint, headers=headers)
    user_info = response.json()
    return {
        'name': user_info.get('name', 'Unknown'),
        'email': user_info.get('email', 'Unknown')
    }

# Example route for signup page
@app.route('/users/signup')
def signup():
    return render_template('signup.html')

# Example route for home page
@app.route('/home')
def home():
    return render_template('home.html')

# Example route for displaying files
@app.route('/files')
def display_files():
    files = get_file_data()
    return render_template('files.html', files=files)

# Example route for previewing a file
@app.route('/preview/<int:file_id>')
def preview_file(file_id):
    # Functionality to preview file
    return render_template('preview.html')

# Example route for downloading a file
@app.route('/download/<int:file_id>')
def download_file(file_id):
    # Functionality to download file
    return send_file('path_to_file')

# Example route for reposting a file
@app.route('/repost/<int:file_id>')
def repost(file_id):
    # Functionality to repost file
    return render_template('repost.html')

# Example route for displaying message logs
@app.route('/message_logs')
def display_message_logs():
    # Functionality to display message logs
    return render_template('message_logs.html')

# Utility function to get file data from database
def get_file_data():
    # Function to fetch file data
    return []

if __name__ == '__main__':
    app.run(debug=True)
