import psycopg2
import os
from dotenv import load_dotenv

load_dotenv('db.env')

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
def upload_file(file_path):
    with open(file_path, 'rb') as file:
        file_data = file.read()
    file_name = os.path.basename(file_path)
    file_type = get_mime_type(file_path)  # Replace with function to get MIME type
    file_size = os.path.getsize(file_path)  # Get file size in bytes

    cursor.execute("""
        INSERT INTO file_storage_2 (file_name, file_data, file_type, file_size)
        VALUES ( %s, %s, %s, %s) RETURNING id;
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
file_id = upload_file('..//AADHAR TEST.docx')
print(f'File uploaded with ID: {file_id}')

# Close the connection
cursor.close()
conn.close()
