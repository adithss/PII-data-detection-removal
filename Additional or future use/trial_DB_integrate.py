import psycopg2
import os
from dotenv import load_dotenv

# Load environment variables from the .env file
load_dotenv('db.env')

# Retrieve database credentials from environment variables
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")

# Connect to PostgreSQL
conn = psycopg2.connect(
    dbname=DB_NAME,
    user=DB_USER,
    host='localhost'
)
cursor = conn.cursor()

# Function to upload a file to PostgreSQL with metadata
def upload_file(file_name,file_path, file_type):
    with open(file_path, 'rb') as file:
        file_data = file.read() # Replace with function to get MIME type
    file_size = os.path.getsize(file_path)  # Get file size in bytes

    # Insert file into file_storage_2 table
    cursor.execute("""
        INSERT INTO file_storage_2 (file_name, file_data, file_type, file_size)
        VALUES (%s, %s, %s, %s) RETURNING id;
    """, (file_name, file_data, file_type, file_size))
    file_id = cursor.fetchone()[0]
    conn.commit()

    return file_id

# Example function to get MIME type (replace with actual implementation)
def get_mime_type(file_path):
    # Example implementation using a library like python-magic or mimetypes
    import mimetypes
    return mimetypes.guess_type(file_path)[0] or 'application/octet-stream'

# Example usage
file_path = '../Aadhar.jpeg'  # Replace with the actual file path
user_id = 23
channel = 'example_channel'
message_text = ''

file_id = upload_file('Aadhar.jpeg', file_path, 'jpeg')
# Insert message into Messages_trial table referencing the file_id
cursor.execute("""
    INSERT INTO Message_logs (timestamp, user_id, channel, message_text, file_id, is_sensitive, is_deleted)
    VALUES (CURRENT_TIMESTAMP, %s, %s, %s, %s, %s, %s);
""", (user_id, channel, message_text, None, True, True))
conn.commit()
print(f'File uploaded with ID: {file_id}')

