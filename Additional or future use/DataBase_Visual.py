import os
from dotenv import load_dotenv
import psycopg2
import pandas as pd
from flask import Flask, render_template

# Initialize Flask application
app = Flask(__name__)

# Load environment variables from the .env file
load_dotenv('db.env')

# Retrieve database credentials from environment variables
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")

# Function to fetch data from PostgreSQL and return as DataFrame
def fetch_data_from_db(table_name):
    try:
        # Connect to the PostgreSQL database without specifying host
        conn = psycopg2.connect(
            dbname=DB_NAME,
            user=DB_USER
        )

        # Create a cursor object using the cursor() method
        cursor = conn.cursor()

        # Execute SQL query to fetch data from the specified table
        cursor.execute(f"SELECT * FROM {table_name}")

        # Fetch all rows from the result set into a list of tuples
        rows = cursor.fetchall()

        # Get the column names from the cursor description
        columns = [desc[0] for desc in cursor.description]

        # Convert the fetched data into a Pandas DataFrame
        df = pd.DataFrame(rows, columns=columns)

        # Close the cursor and connection
        cursor.close()
        conn.close()

        return df

    except psycopg2.Error as e:
        print(f"Error fetching data from PostgreSQL: {e}")
        return None

# Route to display data from message_logs2 table
@app.route('/message_logs')
def display_message_logs():
    table_name = 'message_logs2'

    # Fetch data from PostgreSQL as DataFrame
    df = fetch_data_from_db(table_name)

    if df is not None:
        # Render the DataFrame using message_logs.html template
        return render_template('message_logs.html', table=df.to_html(classes='data', header="true"))
    else:
        return "Error fetching data from database."

# Route to display data from file_storage_2 table
@app.route('/file_storage')
def display_file_storage():
    table_name = 'file_storage_2'

    # Fetch data from PostgreSQL as DataFrame
    df = fetch_data_from_db(table_name)
    
    df = df[['id','file_name','file_type']]

    if df is not None:
        # Render the DataFrame using file_storage.html template
        return render_template('file_storage.html', table=df.to_html(classes='data', header="true"))
    else:
        return "Error fetching data from database."

if __name__ == '__main__':
    app.run(debug=True)
