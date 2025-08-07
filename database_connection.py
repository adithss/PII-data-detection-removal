import psycopg2
import os
from dotenv import load_dotenv

load_dotenv('db.env')

# Database configuration
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER") # Ensure this is in your .env file


def get_db_connection():
    conn = psycopg2.connect(
        dbname=DB_NAME,
        user=DB_USER,
    )
    return conn
