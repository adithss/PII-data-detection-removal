from dotenv import load_dotenv
import os
import psycopg2
from slackkevin import session
load_dotenv('db.env')
load_dotenv()
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_PORT = os.getenv("DB_PORT")
DB_HOST = os.getenv("DB_HOST")
DB_DATABASE=os.getenv("DB_DATABASE")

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
        return dbname
    except psycopg2.Error as e:
        print(f"Error fetching file data: {e}")
       
    finally:
        if conn:
            conn.close()

new=dbshift()
print(new)