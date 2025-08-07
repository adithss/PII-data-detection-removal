import psycopg2
import os
from dotenv import load_dotenv
import logging

# Load environment variables from the .env file
load_dotenv('db.env')

# Retrieve database credentials from environment variables
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD=os.getenv("DB_PASSWORD")
DB_PORT=os.getenv("DB_PORT")
DB_HOST=os.getenv("DB_HOST")

# Connect to PostgreSQL
conn = psycopg2.connect(
    dbname=DB_NAME,
    user=DB_USER,
    password=DB_PASSWORD,
    port = DB_PORT,
    host=DB_HOST
)
cursor = conn.cursor()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def upload_file(file_name,file_path, file_type, is_sensitive=False, is_deleted=False):
    with open(file_path, 'rb') as file:
        file_data = file.read() # Replace with function to get MIME type
    file_size = os.path.getsize(file_path)  # Get file size in bytes
   
    # Insert file into file_storage_2 table
    cursor.execute("""
        INSERT INTO Files (file_name, file_data, file_type, file_size, is_sensitive, is_deleted)
        VALUES (%s, %s, %s, %s, %s, %s) RETURNING id;
    """, (file_name, file_data, file_type, file_size, is_sensitive, is_deleted))
    file_id = cursor.fetchone()[0]
    conn.commit()
    
    #image_blur(file_id)# blurring image function call
    return file_id

def insert_into_database(timestamp_value, user_id_value, channel_value, message_value, files_id, type, issensitive=False, isdeleted= False):
    # Connect to the PostgreSQL database
    conn = psycopg2.connect(
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        port = DB_PORT,
        host=DB_HOST
    )

    # Create a cursor object using the cursor() method
    cursor = conn.cursor()

    # Construct the SQL query
    insert_query = """
        INSERT INTO Logged_Messages (
            timestamp, user_id, channel, message_text, file_id, type, is_sensitive, is_deleted
        ) VALUES (
            to_timestamp(%s), %s, %s, %s, %s, %s, %s, %s
        )"""

    # Execute the query with the values
    cursor.execute(insert_query, (timestamp_value, user_id_value, channel_value, message_value, files_id, type, issensitive, isdeleted))

    # Commit the transaction
    conn.commit()
    
def user_insertion(user_id, username, email):
        
        conn = psycopg2.connect(
            dbname=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD,
            port = DB_PORT,
            host=DB_HOST
        )

        # Create a cursor object using the cursor() method
        cursor = conn.cursor()

        # Construct the SQL query
        insert_query = """
            INSERT INTO slackusers (
                slack_user_id, user_name, email
            ) VALUES (
                 %s, %s, %s
            )
            ON CONFLICT (slack_user_id) DO NOTHING;"""

        # Execute the query with the values
        cursor.execute(insert_query, (user_id, username, email))

        # Commit the transaction
        conn.commit()
