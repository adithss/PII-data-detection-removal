import psycopg2
import os
from dotenv import load_dotenv

load_dotenv('db.env')

# Database configuration
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_PORT = os.getenv("DB_PORT")
DB_HOST = os .getenv("DB_HOST") # Ensure this is in your .env file

def get_db_connection():
    conn = psycopg2.connect(
            dbname=DB_NAME,
            user=DB_USER,
            password = DB_PASSWORD,
            port = DB_PORT,
            host='localhost'
        )
    return conn
