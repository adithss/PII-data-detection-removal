import os
from dotenv import load_dotenv
import io
from flask_cors import CORS
from source_code_patterns import code_patterns_dictionary
from pattern_source_code import select_languages
import json
import logging
from Reading_binary import read_file_binary_from_database
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError
from flask import Flask, render_template, redirect, request, session, url_for, send_file, Response ,jsonify
import psycopg2
import io
from slack_sdk import WebClient
import msal
from debugpy import configure
import requests
from slack_sdk.errors import SlackApiError
from psycopg2 import sql
from flask import Flask, session
from dotenv import dotenv_values, set_key
from functools import wraps
from flask import Flask, render_template, redirect, request, session, url_for, send_file, Response ,jsonify
from flask_session import Session
from flask import Flask, request, render_template, redirect, url_for, flash
from flask_mail import Mail, Message
import random
import string
import psycopg2
from dotenv import load_dotenv
import os
from flask import Flask, request
from flask_bcrypt import Bcrypt

# Load environment variables
load_dotenv('db.env')
load_dotenv()

load_dotenv('ms.env')
# load_dotenv(dotenv_path='ms.env')
load_dotenv('gsso.env')
load_dotenv()


# Load environment variables from .env file
load_dotenv('reset.env')

slack_bot_token = os.environ['SLACK_BOT_TOKEN']
client = WebClient(token=slack_bot_token)


app = Flask(__name__)
bcrypt = Bcrypt(app)

mail = Mail(app)


# Set Slack tokens from environment variables


app = Flask(__name__)
logging.basicConfig(level=logging.INFO)
app.secret_key = os.getenv('FLASK_SECRET_KEY', 'super-secret-key')
logger = logging.getLogger(__name__)
CORS(app)

app.config['SESSION_TYPE'] = 'filesystem'  # Change this as per your needs
Session(app)
# Microsoft Configuration
CLIENT_ID = os.getenv('CLIENT_ID')
CLIENT_SECRET = os.getenv('CLIENT_SECRET')
AUTHORITY = os.getenv('AUTHORITY')  # Ensure this uses the common endpoint
REDIRECT_PATH = os.getenv('REDIRECT_PATH')
SCOPE = os.getenv('SCOPE').split() if os.getenv('SCOPE') else ['User.Read']

# Google OAuth Configuration
GOOGLE_CLIENT_ID = os.getenv('GOOGLE_CLIENT_ID')
GOOGLE_CLIENT_SECRET = os.getenv('GOOGLE_CLIENT_SECRET')
GOOGLE_REDIRECT_URI = os.getenv('GOOGLE_REDIRECT_URI')

# Configure MSAL
msal_app = msal.ConfidentialClientApplication(
    CLIENT_ID,
    authority=AUTHORITY,
    client_credential=CLIENT_SECRET,
    token_cache=None
)

# Convert SCOPE to list if it's not already a list, tuple, or set
if SCOPE:
    if not isinstance(SCOPE, (list, tuple, set)):
        SCOPE = [SCOPE]  # Assuming SCOPE is a single scope string
else:
    SCOPE = []  # Default to an empty list if SCOPE is not set

app.config['SECRET_KEY'] = 'super-secret-key'


# Database configuration (load from .env file)
# DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_PORT = os.getenv("DB_PORT")
DB_HOST = os.getenv("DB_HOST")
DB_DATABASE = os.getenv("DB_DATABASE")
app.config['DB_NAME'] = 'Slack'

def check_session():
    if 'user' not in session:
        if checkuser():
            return False
        else:
            return True
        
    else:
        return True

def checkuser():
    #conn = None
    try:
        conn = psycopg2.connect(
        dbname=os.getenv("DB_DATABASE"),
        user=DB_USER,
        password=DB_PASSWORD,
        port = DB_PORT,
        host=DB_HOST
    )
        cursor = conn.cursor()
        select_query = "SELECT name,email FROM currentuser"
        cursor.execute(select_query)
        rows = cursor.fetchone()
       

        if rows:
          name = rows[0]
          email = rows[1]
          user_data={'name':name,'email':email}
          session['user']=user_data
          #user= session.get('user')
          if name == '*****':
               #return redirect('http://localhost:3000')
               return True
          else:
            #  user= session.get('user')
            #  print(user['name'])
            #  return render_template('admin_portal.html', user=name)
            return False
        else:
            return True
        #     user= session.get('user')
        #   if name == '*****':
        #     return redirect('http://localhost:3000')
        #   else:
        #     
        # if not check_session():
        #     return redirect('http://localhost:3000')
        # else:
        #      user= session.get('user')
        #      print(user['name'])
        #      return render_template('admin_portal.html', user=name)
    except psycopg2.Error as e:
        print(f"Error fetching file data: {e}")
        return []
    finally:
        if conn:
            cursor.close()
            conn.close()


# Example route for rendering the login page
@app.route('/')
def index():
    print("Session content at index:", session)
    if not check_session():
        return redirect('http://localhost:3000')
    return render_template('home.html', user=session.get('user'))

@app.route('/login')
def login():
    print(" login  ilotu keri")
    login_url = msal_app.get_authorization_request_url(
        scopes=SCOPE,
        redirect_uri=url_for('authorized', _external=True)
    )
    return redirect(login_url)

@app.route(REDIRECT_PATH)
def authorized():
    print(" auth ilotu keri")
    if request.args.get('code'):
        result = msal_app.acquire_token_by_authorization_code(
            request.args['code'],
            scopes=SCOPE,
            redirect_uri=url_for('authorized', _external=True)
        )

        if 'error' in result:
            return f"Error: {result['error']}"

        # Extract user information
        name = result['id_token_claims'].get('name', 'Unknown')
        email = result['id_token_claims'].get('preferred_username', 'Unknown')
        print(" nmae =",name)
        # Store user details in session
        session['user'] = {
            'name': name,
            'email': email,
        }
        print(" session ilotu keri")

        # Optionally save user to database
        add_user_to_db()

        return redirect(url_for('profile'))
    
    return redirect('http://localhost:5000/')

        


@app.route('/profile')
def profile():
    print("Session content at profile:", session)
    if not check_session():
        return redirect('http://localhost:3000')
    return render_template('home.html', user=session.get('user'))

@app.route('/home')
def home():
    print("Session content at home:", session)
    user = session.get('user')
    if not check_session():
        return redirect('http://localhost:3000')
    return render_template('home.html', user=user)

def add_user_to_db():
    if 'user' in session:
        user = session['user']
        name = user['name']
        email = user['email']
        db_name = email.replace('@', '_').replace('.', 'k')

        try:
            # Connect to the PostgreSQL database
            conn = psycopg2.connect(
                dbname=DB_DATABASE,
                user=DB_USER,
                password=DB_PASSWORD,
                port=DB_PORT,
                host=DB_HOST
            )
            cursor = conn.cursor()

            # Check if the user already exists
            cursor.execute("SELECT * FROM sso_users WHERE email = %s", (email,))
            existing_user = cursor.fetchone()

            if not existing_user:
                # Insert the user into the database
                cursor.execute("INSERT INTO sso_users (name, email,database_name) VALUES (%s, %s, %s)", (name, email,db_name))
                conn.commit()
                create_user_database()
                return 'User added to database successfully!'
            else:
                return 'User already exists in the database.'

        except psycopg2.Error as e:
            print(f"Error adding user to database: {e}")
            return 'Error adding user to database.'
        finally:
            if conn:
                conn.close()

    return redirect(url_for('index'))

@app.route('/log')
def log():
    auth_url = f"https://accounts.google.com/o/oauth2/auth?response_type=code&client_id={GOOGLE_CLIENT_ID}&redirect_uri={GOOGLE_REDIRECT_URI}&scope=email%20profile%20openid"

    return redirect(auth_url)

# Route for logging out and clearing session
@app.route('/logout')
def logout():
    session.clear()
    # conn = psycopg2.connect(
    #  dbname=os.getenv("DB_DATABASE"),
    #  user=DB_USER,
    #  password=DB_PASSWORD,
    #  port = DB_PORT,
    #  host=DB_HOST
    # )
       
    # cursor = conn.cursor()
    # update_query = "update currentuser set name='*****' where id=1"
    # cursor.execute(update_query)
    # conn.commit()
    # conn = None
    try:
        conn = psycopg2.connect(
        dbname=os.getenv("DB_DATABASE"),
        user=DB_USER,
        password=DB_PASSWORD,
        port = DB_PORT,
        host=DB_HOST
    )
        cursor = conn.cursor()
        update_query = "update currentuser set name='*****' where id=1"
        cursor.execute(update_query)
        conn.commit() 
        return redirect('http://localhost:3000')
    except psycopg2.Error as e:
        print(f"Error fetching file data: {e}")
        #return []
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()
    return redirect('http://localhost:3000')

# Route for handling OAuth2 callback from Google
@app.route('/oauth2callback')
def oauth2callback():
    code = request.args.get('code')
    token_url = "https://accounts.google.com/o/oauth2/token"
    token_params = {
        'code': code,
        'client_id': GOOGLE_CLIENT_ID,
        'client_secret': GOOGLE_CLIENT_SECRET,
        'redirect_uri': GOOGLE_REDIRECT_URI,
        'grant_type': 'authorization_code'
    }

    # Exchange authorization code for access token
    response = requests.post(token_url, data=token_params)
    token_data = response.json()
    access_token = token_data.get('access_token')

    # Get user info using the access token
    if access_token:
        userinfo_url = "https://www.googleapis.com/oauth2/v1/userinfo"
        headers = {'Authorization': f'Bearer {access_token}'}
        user_info_response = requests.get(userinfo_url, headers=headers)
        user_info = user_info_response.json()

        # Store user info in session
        session['google_token'] = access_token
        session['user'] = {
            'name': user_info.get('name', ''),
            'email': user_info.get('email', ''),
            'google_sub': user_info.get('sub', '')  # Include Google sub ID
        }
        print("google ethi")
        
        # Example: Save user to database if not already saved
        add_user_to_db()
        update_db_name()
       
        return redirect(url_for('gprofile'))
    else:
        return 'Failed to get access token'
        
# Route for displaying user profile
@app.route('/gprofile')
def gprofile():
    print("Session content at gprofile:", session)
    user = session.get('user')
    if not check_session():
        return redirect('http://localhost:3000')
    return render_template('home.html',user=user)


"""# Function to save user to database
def save_user_to_dbase(user):
    conn = None
    try:
        conn = psycopg2.connect(
            dbname=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD,
            port=DB_PORT,
            host=DB_HOST
        )
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM users WHERE email = %s", (user['email'],))
        existing_user = cursor.fetchone()

        if not existing_user:
            cursor.execute("INSERT INTO users (name, email) VALUES (%s, %s)", (user['name'], user['email']))
            conn.commit()
            print("User added to database.")

    except psycopg2.Error as e:
        print(f"Error saving user to database: {e}")
    finally:
        if conn:
            conn.close()
"""

# Define function to check session


   


#adding new user to the database 
def add_user_to_db():
    if 'user' in session:
        user = session['user']
        name = user['name']
        email = user['email']
        db_name = email.replace('@', '_').replace('.', 'k')

        try:
            # Connect to the PostgreSQL database
            conn = psycopg2.connect(
                dbname=DB_DATABASE,
                user=DB_USER,
                password=DB_PASSWORD,
                port=DB_PORT,
                host=DB_HOST
            )
            cursor = conn.cursor()

            # Check if the user already exists
            cursor.execute("SELECT * FROM sso_users WHERE email = %s", (email,))
            existing_user = cursor.fetchone()

            if not existing_user:
                # Insert the user into the database
                cursor.execute("INSERT INTO sso_users (name, email,database_name) VALUES (%s, %s, %s)", (name, email,db_name))
                conn.commit()
                create_user_database()
                return 'User added to database successfully!'
            else:
                return 'User already exists in the database.'

        except psycopg2.Error as e:
            print(f"Error adding user to database: {e}")
            return 'Error adding user to database.'
        finally:
            if conn:
                conn.close()

    return redirect('http://localhost:5000/')  # Redirect to the homepage if user is not in session

#new user database creation
def create_user_database():
    if 'user' in session:
        user = session['user']
        user_email = user['email']
    else:
        user_email = session.get('email')

    db_name = user_email.replace('@', '_').replace('.', 'k')

    try:
        # Connect to the PostgreSQL server
        conn = psycopg2.connect(
            dbname=app.config['DB_NAME'],  # Connect to the default database to create a new one
            user=DB_USER,
            password=DB_PASSWORD,
            port=DB_PORT,
            host=DB_HOST
        )
        conn.autocommit = True  # Autocommit mode to create database
        cursor = conn.cursor()

        # Create the new user database
        cursor.execute(sql.SQL("CREATE DATABASE {}").format(sql.Identifier(db_name)))

        print(f"Database {db_name} created successfully.")

        # Connect to the new user database to create tables
        user_conn = psycopg2.connect(
            dbname=db_name,
            user=DB_USER,
            password=DB_PASSWORD,
            port=DB_PORT,
            host=DB_HOST
        )
        user_cursor = user_conn.cursor()

        # Create the files table
        user_cursor.execute("""CREATE TABLE files (
            id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
            file_name VARCHAR(255),
            file_data BYTEA,
            file_type VARCHAR(100),
            file_size BIGINT,
            is_sensitive BOOLEAN,
            is_deleted BOOLEAN
        );
        """)

        # Create the slackusers table
        user_cursor.execute("""
        CREATE TABLE slackusers (
            slack_user_id VARCHAR(255) PRIMARY KEY,
            user_name VARCHAR(255),
            email VARCHAR(255)
        );
        """)

        # Create the logged_messages table
        user_cursor.execute("""
        CREATE TABLE logged_messages (
            timestamp TIMESTAMP WITHOUT TIME ZONE,
            user_id VARCHAR(255),
            channel VARCHAR(255),
            message_text TEXT,
            file_id BIGINT,
            type VARCHAR(50),
            is_sensitive BOOLEAN,
            is_deleted BOOLEAN
        );
        """)

        user_conn.commit()
        print(f"Tables created successfully in database {db_name}.")

    except psycopg2.Error as e:
        print(f"Error creating user database or tables: {e}")
    finally:
        if conn:
            conn.close()
        if user_conn:
            user_conn.close()


'''
# Example route for handling OAuth2 callback
@app.route('/oauth2callback')
def oauth2callback():
    error = request.args.get('error')
    if error == 'access_denied':
        logger.info("User canceled OAuth flow.")
        return redirect('http://localhost:3000')  # Redirect to login page
    else:
        token = request.args.get('token')
        # Handle token as needed (e.g., store in session, redirect to another page)
        return redirect('/home')  # Redirect to home page or another route

'''
# Example route for signup page
@app.route('/users/signup')
def signup():
    if not check_session():
        return redirect('http://localhost:3000')
    return render_template('signup.html')



def get_file_data():
    conn = None
    try:
        conn = psycopg2.connect(
        dbname=app.config['DB_NAME'],
        user=DB_USER,
        password=DB_PASSWORD,
        port = DB_PORT,
        host=DB_HOST
    )
        cursor = conn.cursor()
        select_query = "SELECT id, file_name, file_type, is_sensitive, is_deleted FROM Files"
        cursor.execute(select_query)
        rows = cursor.fetchall()
        return rows
    except psycopg2.Error as e:
        print(f"Error fetching file data: {e}")
        return []
    finally:
        if conn:
            conn.close()
            
def process_file_data_for_preview(file_data, file_type):
    if file_type == 'application/pdf' or file_type.endswith('pdf'):
        # For PDF files, return a PDF viewer response
        return Response(file_data, mimetype='application/pdf')
    elif file_type.startswith('image/') or file_type.lower().endswith(('jpg', 'jpeg', 'png')):
        # For images, return an image response
        return Response(file_data, mimetype=file_type)
    elif file_type in ['application/msword', 'application/vnd.openxmlformats-officedocument.wordprocessingml.document'] or file_type.endswith(('document','docx')):
        # For Word documents, return a Word document response
        return render_template('placeholder.html')
    else:
        # Handle other file types as needed
        return render_template('placeholder.html')

# @app.route('/')
# def index():
#     files = get_file_data()
#     return render_template('index.html', files=files)

@app.route('/files')
def display_files():
    if not check_session():
        return redirect('http://localhost:3000')
    files = get_file_data()
    return render_template('files.html', files=files)

@app.route('/h')
def admin_portal_disp():
    if not check_session():
        return redirect('http://localhost:3000')
    return render_template('admin_portal.html')

@app.route('/analytics')
def analytics():
    if not check_session():
        return redirect('http://localhost:3000')
    return render_template('analytics.html')



@app.route('/control')
def control():
    if not check_session():
        return redirect('http://localhost:3000')
    return render_template('control.html')

@app.route('/slack')
def slack():
    if not check_session():
        return redirect('http://localhost:3000')
    return render_template('slack_copy.html')

@app.route('/feedback')
def feedback():
    if not check_session():
        return redirect('http://localhost:3000')
    return render_template('feedback.html')

@app.route('/firstpage')
def firstpage():
    if not check_session():
        return redirect('http://localhost:3000')
    return render_template('firstpage.html')

@app.route('/help')
def help():
    if not check_session():
        return redirect('http://localhost:3000')
    return render_template('help.html')

@app.route('/slack_control')
def slack_control_display():
    if not check_session():
        return redirect('http://localhost:3000')
    return render_template('slack_control.html')

@app.route('/slack_analytics')
def slack_analytics():
    if not check_session():
        return redirect('http://localhost:3000')
    return render_template('slack_analytics.html')

# @app.route('/message_logs')
# def display_message_logs():
#     conn = None
#     try:
#         conn = psycopg2.connect(
#         dbname=DB_NAME,
#         user=DB_USER,
#         password=DB_PASSWORD,
#         port = DB_PORT,
#         host='localhost'
#     )
#         cursor = conn.cursor()
#         select_query = "SELECT * FROM Logged_messages where user_id!='None' and message_text!='None' and message_text is not null and message_text!=''"
#         cursor.execute(select_query)
#         rows = cursor.fetchall()

#         # Assuming you have a template called 'message_logs.html' to display the data
#         return render_template('message_logs.html', logs=rows)

#     except psycopg2.Error as e:
#         print(f"Error fetching message logs: {e}")
#         return "Error fetching message logs", 500
#     finally:
#         if conn:
#             conn.close()
@app.route('/message_logs')
def display_message_logs():
    if not check_session():
        return redirect('http://localhost:3000')
    conn = None
    try:
        conn = psycopg2.connect(
        dbname=app.config['DB_NAME'],
        user=DB_USER,
        password = DB_PASSWORD,
        port = DB_PORT,
        host=DB_HOST
    )
        cursor = conn.cursor()
        select_query = "SELECT * FROM Logged_messages where user_id!='None' and message_text!='None' and message_text is not null and message_text!=''"
        cursor.execute(select_query)
        rows = cursor.fetchall()

        # Assuming you have a template called 'message_logs.html' to display the data
        return render_template('message_logs.html', logs=rows)

    except psycopg2.Error as e:
        print(f"Error fetching message logs: {e}")
        return "Error fetching message logs", 500
    finally:
        if conn:
            conn.close()

@app.route('/preview/<int:file_id>')
def preview_file(file_id):
    if not check_session():
        return redirect('http://localhost:3000')
    conn = None
    try:
        conn = psycopg2.connect(
            dbname=app.config['DB_NAME'],
            user=DB_USER,
            password=DB_PASSWORD,
            port = DB_PORT,
            host=DB_HOST
        )
        cursor = conn.cursor()
        select_query = "SELECT file_data, file_type FROM Files WHERE id = %s"
        cursor.execute(select_query, (file_id,))
        file_data, file_type = cursor.fetchone()

        # Assuming you have a function to process the file_data for preview
        preview_content = process_file_data_for_preview(file_data, file_type)

        # Return a response for previewing
        return preview_content

    except psycopg2.Error as e:
        print(f"Error previewing file: {e}")
        return "Error previewing file", 500
    finally:
        if conn:
            conn.close()

@app.route('/download/<int:file_id>')
def download_file(file_id):
    if not check_session():
        return redirect('http://localhost:3000')
    conn = None
    try:
        conn = psycopg2.connect(
            dbname=app.config['DB_NAME'],
            user=DB_USER,
            password=DB_PASSWORD,
            port = DB_PORT,
            host=DB_HOST
        )
        cursor = conn.cursor()
        select_query = "SELECT file_data, file_type, file_name FROM Files WHERE id = %s"
        cursor.execute(select_query, (file_id,))
        file_data, file_type, file_name = cursor.fetchone()

        # Send the file as an attachment for download
        return send_file(io.BytesIO(file_data), mimetype=file_type, as_attachment=True, download_name=f"{file_name.split('.')[0]}_file_id-{file_id}.{file_type.split('/')[-1]}")

    except psycopg2.Error as e:
        print(f"Error downloading file: {e}")
        return "Error downloading file", 500
    finally:
        if conn:
            conn.close()
            
# Check Box Integration
def repost_message(channel_id, message_ts):
    try:
        # Fetch the original message
        response = client.conversations_history(channel=channel_id, latest=message_ts, limit=1, inclusive=True)
        message = response['messages'][0]['text']
        
        # Repost the message
        repost_response = client.chat_postMessage(channel=channel_id, text=message)
        
        print(f"Message reposted with new timestamp: {repost_response['ts']}")
    except SlackApiError as e:
        print(f"Error reposting message: {e.response['error']}")

            
# Check Box Integration
@app.route('/repost/<int:file_id>')
def repost(file_id):
    if not check_session():
        return redirect('http://localhost:3000')     
    conn = None
    try:
        conn = psycopg2.connect(
            dbname=app.config['DB_NAME'],
            user=DB_USER,
            password=DB_PASSWORD,
            port = DB_PORT,
            host=DB_HOST
        )
        cursor = conn.cursor()
        select_query = "SELECT f.file_data, f.file_type, f.file_name, l.user_id, l.timestamp, l.channel FROM Files f, logged_messages l WHERE id = %s and file_id=id"
        
        cursor.execute(select_query, (file_id,))
        file_data, file_type, file_name, user_id, timestamp, channel = cursor.fetchone()
        print(user_id)
        
    except Exception as e:
        print(f'{e}')
    
    read_file_binary_from_database('Files', file_id, 'output_files')

    for file in os.listdir('output_files'):
            filepath= os.path.join('output_files', file)

    print(filepath)
    try:
        with open(filepath, 'rb') as file:
            pass

            response = client.files_upload_v2(
                channels=channel,
                file=file,
                filename=f"{file_name}",
                initial_comment="Reposted File"
            )
            if not response["ok"]:
                logger.error(f"Failed to upload Doc: {response['error']}")
            else:
                logger.info(f"File uploaded to channel {channel}")
                
    except Exception as e:
        logger.error(f"Error uploading file: {e}")
        
    os.remove(filepath)
        
    return render_template('redirect_after_repost.html')

# Define your redirect endpoint
@app.route('/your_redirect_endpoint')
def your_redirect_endpoint():
    if not check_session():
        return redirect('http://localhost:3000')
    return redirect('/files')

@app.route('/checkbox')
def see():
    if not check_session():
        return redirect('http://localhost:3000')
    return render_template('checkbox.html')

@app.route('/submit_languages', methods=['POST'])
def submit_languages():
    if not check_session():
        return redirect('http://localhost:3000')
    selected_languages = request.json['languages']
    
    # Store selected languages in a Python file
    with open('selected_languages.py', 'w') as f:
        f.write(f"selected_languages = {json.dumps(selected_languages)}\n")
    
    return jsonify({'message': 'Languages stored successfully'})


@app.route('/dashboard')
def go_to_dashboard():
    if not check_session():
        return redirect('http://localhost:3000')
    return redirect('http://localhost:8050')


def dbshift():
    conn = None
    try:
        conn = psycopg2.connect(
        dbname=DB_DATABASE,
        user=DB_USER,
        password=DB_PASSWORD,
        port = DB_PORT,
        host=DB_HOST
    )
        cursor = conn.cursor()
        
        user=session.get('user')
        email=user['email']
        select_query = "SELECT database_name FROM sso_users WHERE email=%s"

        # Execute the query with parameters
        cursor.execute(select_query, (email,))
        print("db ethi")
        # Fetch all rows from the result
        rows = cursor.fetchone()

        if rows:
            dbname=rows[0]
        print(dbname)
        app.config['DB_NAME']=dbname
        return dbname
    except psycopg2.Error as e:
        print(f"Error fetching file data: {e}")
       
    finally:
        if conn:
            conn.close()

@app.route('/notification')
def notification():
    return redirect(url_for('complaint_view'))

def update_db_name():
    db_name = dbshift()
    if db_name:
        set_key('db.env', 'DB_NAME', db_name)
        print({'message': f'DB_NAME updated to {db_name}'})
    else:
        print({'message': 'DB_NAME update failed'})


@app.route('/complaint_view')
def complaint_view():
    return render_template('complaint_view.html')

# Route for complaint form page
@app.route('/customer')
def complaint_form():
    return render_template('customer.html')

# Route for complaints page
@app.route('/complaints')
def complaints():
    return render_template('complaints.html')

# Route to handle form submission
@app.route('/submit-complaint', methods=['POST'])
def submit_complaint():
    name = request.form['name']
    email = request.form['email']
    complaint_type = request.form['complaint-type']
    details = request.form['details']

    complaint = {
        "name": name,
        "email": email,
        "complaintType": complaint_type,
        "details": details
    }

    # In a real application, save the complaint to a database
    # For this example, save to a JSON file or use a session

    # Here we are using a JSON file as an example
    try:
        with open('complaints.json', 'r') as file:
            complaints = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        complaints = []

    complaints.append(complaint)
    with open('complaints.json', 'w') as file:
        json.dump(complaints, file)

    return redirect(url_for('index'))

# Route to get complaints data (for displaying in complaints.html)
@app.route('/get-complaints', methods=['GET'])
def get_complaints():
    import json
    try:
        with open('complaints.json', 'r') as file:
            complaints = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        complaints = []

    return jsonify(complaints)

# from flask import Flask, request, render_template, redirect, url_for, flash
# from flask_mail import Mail, Message
# import random
# import string
# import psycopg2
# from dotenv import load_dotenv
# import os
# from flask import Flask, request
# from flask_bcrypt import Bcrypt

# app = Flask(__name__)
# bcrypt = Bcrypt(app)

# # Load environment variables from .env file
# load_dotenv('reset.env')

# app = Flask(__name__)
# app.secret_key = os.getenv('FLASK_SECRET_KEY')  # Set your secret key for Flask session

# Flask-Mail configuration using environment variables
app.config['MAIL_SERVER'] = 'smtp.gmail.com'  # SMTP server address for Gmail
app.config['MAIL_PORT'] = 587  # SMTP port (typically 587 for TLS)
app.config['MAIL_USE_TLS'] = True  # Enable TLS encryption
app.config['MAIL_USERNAME'] = os.getenv('MAIL_USERNAME')  # Your email username
app.config['MAIL_PASSWORD'] = os.getenv('MAIL_PASSWORD')  # Your email password or app-specific password
app.config['MAIL_DEFAULT_SENDER'] = os.getenv('MAIL_USERNAME')  # Default sender email address

# mail = Mail(app)

# Function to generate a random reset token
def generate_reset_token(length=6):
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=length))

# Function to connect to the PostgreSQL database
def get_db_connection():
    print("connection set aayi")
    return psycopg2.connect(
        dbname=os.getenv('DB_DATABASE'),
        user=os.getenv('DB_USER'),
        password=os.getenv('DB_PASSWORD'),
        host=os.getenv('DB_HOST'),
        port=os.getenv('DB_PORT')
    )






# Flask-Mail configuration using environment variables
app.config['MAIL_SERVER'] = 'smtp.gmail.com'  # SMTP server address for Gmail
app.config['MAIL_PORT'] = 587  # SMTP port (typically 587 for TLS)
app.config['MAIL_USE_TLS'] = True  # Enable TLS encryption
app.config['MAIL_USERNAME'] = os.getenv('MAIL_USERNAME')  # Your email username
app.config['MAIL_PASSWORD'] = os.getenv('MAIL_PASSWORD')  # Your email password or app-specific password
app.config['MAIL_DEFAULT_SENDER'] = os.getenv('MAIL_USERNAME')  # Default sender email address

mail = Mail(app)

# Function to generate a random reset token
def generate_reset_token(length=6):
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=length))

# Function to connect to the PostgreSQL database
def get_db_connection():
    print("connection set aayi")
    return psycopg2.connect(
        dbname=os.getenv('DB_DATABASE'),
        user=os.getenv('DB_USER'),
        password=os.getenv('DB_PASSWORD'),
        host=os.getenv('DB_HOST'),
        port=os.getenv('DB_PORT')
    )

@app.route('/reset_password', methods=['GET', 'POST'])
def reset_password():
    conn = None
    try:
        print("funtion il keri")
        if request.method == 'POST':
            email = request.form['email']
            print("mail kiti",email)
            token = generate_reset_token()
            print("token kiti",token)
            conn = get_db_connection()
            cur = conn.cursor()
            cur.execute('UPDATE users SET reset_token = %s WHERE email = %s', (token, email))
            print("curset execute aayii")
            conn.commit()
            cur.close()
            conn.close()
            print("off ath kainj")
            msg = Message('Password Reset Request', recipients=[email])
            print("mesg set aki")
            msg.body = f'Your password reset code is {token}'
            print("mesg body set aki")

            mail.send(msg)
            print("mail set aayi")

            flash('A password reset code has been sent to your email.', 'info')
            return redirect('/verify_reset_token')  # Redirect back to the same endpoint

        # If method is GET, render the reset_password.html template
        return render_template('reset_password.html')

    except psycopg2.Error as e:
        print(f"Error: {e}")
        flash('An error occurred while processing your request.', 'danger')
        return redirect(url_for('reset_password'))  # Redirect back to the same endpoint

    finally:
        if conn:
            conn.close()

@app.route('/verify_reset_token', methods=['GET', 'POST'])
def verify_reset_token():
    if request.method == 'POST':
        email = request.form['email']
        token = request.form['token']
        new_password = request.form['new_password']
        print("pass kiti")
        hashed_password = bcrypt.generate_password_hash(new_password).decode('utf-8')
        conn = get_db_connection()
        cur = conn.cursor()
        print("cur set aayi")
        cur.execute("SELECT reset_token FROM users WHERE email = %s", (email,))
        stored_token = cur.fetchone()
        if stored_token and stored_token[0] == token:
            cur.execute("UPDATE users SET password = %s, reset_token = NULL WHERE email = %s", (hashed_password, email))
            conn.commit()
            print("update set aayi")
            flash('Your password has been reset.', 'success')
        else:
            flash('Invalid reset token.', 'danger')
        cur.close()
        conn.close()
        return redirect('http://localhost:3000')

    return render_template('verify_reset_token.html')

if __name__ == '__main__':
    app.run(debug=True)
