import os
from dotenv import load_dotenv
import psycopg2
import pandas as pd
import matplotlib.pyplot as plt
import nlp

# Load environment variables from the .env file
load_dotenv('db.env')

# Retrieve database credentials from environment variables
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_PORT = os.getenv("DB_PORT")
DB_HOST = os .getenv("DB_HOST")


# Connect to the PostgreSQL database
conn = psycopg2.connect(
    dbname=DB_NAME,
    user=DB_USER,
    password = DB_PASSWORD,
    port = DB_PORT,
    host='localhost'  # You can remove this line if you are connecting to localhost by default
)

# Create a cursor object using the cursor() method
cursor = conn.cursor()

# Execute a SQL query to fetch table names
cursor.execute("SELECT table_name FROM information_schema.tables WHERE table_schema = 'public'")

table_name = 'files'
cursor.execute(f"SELECT * FROM {table_name}")




# Fetch all rows from the result set into a list of tuples
rows = cursor.fetchall()

# Get the column names from the cursor description
columns = [desc[0] for desc in cursor.description]

# Convert the fetched data into a Pandas DataFrame
df = pd.DataFrame(rows, columns=columns)
#print(df.info())

print(df)

table_name = 'logged_messages'
cursor.execute(f"SELECT user_id,message_text FROM {table_name} where is_sensitive=True")


# Fetch all rows from the result set into a list of tuples
rows = cursor.fetchall()

print(rows)

print("***********")



# Get the column names from the cursor description
columns = [desc[0] for desc in cursor.description]

print(columns)

df1 = pd.DataFrame(rows, columns=columns)
print(df1)
#here sensitive_data_pattern is a Dictionary key=messages and values=pattern(aadhaar pattern)
#sensitive data pattern not yet implemented
#use function to receive the dictionary after getting dictionary after identifying 


sensitive_data = {'5555':'pin','4322':'pin','8848523564':'phone','9878':'pin','432215245683':'aadhaar','412345678901':'aadhaar'}

df1['message_text'] = df1['message_text'].astype(str)
column_index=1
print(df1.iloc[:, column_index])
df1['Sensitive_Data_pattern'] = df1['message_text'].map(sensitive_data)
#print(type(df1['message_text']))
print(df1)
# Close the cursor and connection
cursor.close()
conn.close()
