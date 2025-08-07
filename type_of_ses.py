import os
from dotenv import load_dotenv
import psycopg2
import pandas as pd
from nlp import tag_data  # Assuming tag_data is defined in nlp.py

# Load environment variables from the .env file
load_dotenv('db.env')

# Retrieve database credentials from environment variables
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD=os.getenv("DB_PASSWORD")
DB_PORT=os.getenv("DB_PORT")
DB_HOST=os.getenv("DB_HOST")

# Connect to the PostgreSQL database
conn = psycopg2.connect(
    dbname=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD,
            port=DB_PORT,
            host='localhost'  # You can remove this line if you are connecting to localhost by default
)

# Create a cursor object using the cursor() method
cursor = conn.cursor()

# Execute a SQL query to fetch table names
cursor.execute("SELECT table_name FROM information_schema.tables WHERE table_schema = 'public'")

table_name = 'files'
cursor.execute(f"SELECT * FROM {table_name}")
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

# Close the cursor and connection
cursor.close()
conn.close()

# Iterate over the dataframe and tag sensitive data
for index, row in df.iterrows():
    message = row.to_dict()  # Convert each row to a dictionary (assuming each row is a message)
    sensitive_data = tag_data(message)
    
    print(f"Sensitive data for row {index}:")
    for label, data_set in sensitive_data.items():
        if data_set:
            print(f"- {label}: {list(data_set)}")
        else:
            print(f"- {label}: No sensitive data detected")
    print()  # Print an empty line for separation
