import psycopg2
import os
from dotenv import load_dotenv

load_dotenv('db.env')

# Database configuration
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER") # Ensure this is in your .env file\
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_PORT = os.getenv("DB_PORT")
DB_HOST = os.getenv("DB_HOST")
def get_db_connection():
    print(DB_NAME)
    conn = psycopg2.connect(
            dbname=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD,
            port = DB_PORT,
            host=DB_HOST
        )
    return conn
