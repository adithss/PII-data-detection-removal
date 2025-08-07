import os
from dotenv import load_dotenv
import psycopg2
import pandas as pd
import matplotlib.pyplot as plt
import mpld3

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

table_name = 'logging_trial'
cursor.execute(f"SELECT * FROM {table_name}")

# Fetch all rows from the result set into a list of tuples
rows = cursor.fetchall()

# Get the column names from the cursor description
columns = [desc[0] for desc in cursor.description]

# Convert the fetched data into a Pandas DataFrame
df = pd.DataFrame(rows, columns=columns)

# Generate plots
counts = df.groupby('user_id')['is_sensitive'].value_counts().unstack(fill_value=0)

# Plot 1: Histogram
plt.hist(df['is_sensitive'].astype(str), color=(0.8, 0.5, 1))
plt.title('Sensitive Data Sent')
plt.xlabel('Categories')
plt.ylabel('Counts')
hist_html = mpld3.fig_to_html(plt.gcf())

# Plot 2: Stacked Bar Chart
plt.figure(figsize=(10, 6))
counts.plot(kind='bar', stacked=True, color=['hotpink', 'purple'], width=0.8)
plt.title('Count of True/False Values by User')
plt.xlabel('User ID')
plt.ylabel('Count')
plt.xticks(rotation=0)
plt.legend(['False', 'True'], loc='upper right')
bar_html = mpld3.fig_to_html(plt.gcf())

# Close the cursor and connection
cursor.close()
conn.close()

# HTML template to embed the plots
html_template = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Matplotlib Plots in HTML</title>
    <script src="https://cdn.jsdelivr.net/npm/mpld3@0.5.5/dist/mpld3.min.js"></script>
</head>
<body>
    <h1>Matplotlib Plots</h1>
    <h2>Histogram: Sensitive Data Sent</h2>
    {hist_html}

    <h2>Stacked Bar Chart: Count of True/False Values by User</h2>
    {bar_html}
</body>
</html>
"""

# Save the HTML content to a file
with open('matplotlib_plots.html', 'w') as f:
    f.write(html_template)

print("HTML file generated: matplotlib_plots.html")
