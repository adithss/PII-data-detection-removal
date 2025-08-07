import os
from dotenv import load_dotenv
import psycopg2
import pandas as pd
import matplotlib.pyplot as plt

# Load environment variables from the .env file
load_dotenv('db.env')

# Retrieve database credentials from environment variables
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")


# Connect to the PostgreSQL database
conn = psycopg2.connect(
    dbname=DB_NAME,
    user=DB_USER,
    host="localhost"  # You can remove this line if you are connecting to localhost by default
)

# Create a cursor object using the cursor() method
cursor = conn.cursor()

# Execute a SQL query to fetch table names
cursor.execute("SELECT table_name FROM information_schema.tables WHERE table_schema = 'public'")

table_name = 'logged_messages'
cursor.execute(f"SELECT * FROM {table_name}")

# Fetch all rows from the result set into a list of tuples
rows = cursor.fetchall()

# Get the column names from the cursor description
columns = [desc[0] for desc in cursor.description]

# Convert the fetched data into a Pandas DataFrame
df = pd.DataFrame(rows, columns=columns)
print(df.info())

print(df)
df.to_csv('data.csv')

# Close the cursor and connection

cursor.close()
conn.close()