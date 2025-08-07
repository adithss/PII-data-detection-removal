import dash
import dash_core_components as dcc
import dash_html_components as html
import dash_table
from dash.dependencies import Input, Output
import pandas as pd
from flask import Flask
from dotenv import load_dotenv
import os
from flask_cors import CORS
from sqlalchemy import create_engine
import numpy as np

# Load environment variables
load_dotenv('db.env')

app = Flask(__name__)
CORS(app)

# Database configuration
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER") # Ensure this is in your .env file

# Initialize the Flask server
server = Flask(__name__)
app = dash.Dash(__name__, server=server)

# SQLAlchemy connection string
DATABASE_URL = f"postgresql://{DB_USER}@localhost/{DB_NAME}"
engine = create_engine(DATABASE_URL)

# Function to fetch data from database and filter out rows where a specific column is None
def fetch_data(query):
    try:
        df = pd.read_sql(query, engine)
        print(df)
        # Replace 'column_name' with the actual name of your column
        df_filtered = df[df['message_text']!= np.NaN]
        print(df_filtered)
        return df_filtered
    
    except Exception as e:
        print(f"Error fetching data: {str(e)}")
        return pd.DataFrame()  # Return an empty DataFrame in case of error

app.layout = html.Div([
    html.H1("Real-Time Dashboard"),
    dash_table.DataTable(
        id='data-table',
        columns=[{"name": i, "id": i} for i in fetch_data("SELECT * FROM logged_messages").columns],
        data=fetch_data("SELECT * FROM logged_messages").to_dict('records'),
    ),
    
    dash_table.DataTable(
        id='query-table',
        columns=[{"name": i, "id": i} for i in fetch_data("SELECT * FROM logged_messages").columns],
        data=fetch_data("SELECT * FROM logged_messages").to_dict('records'),
    ),
        
    dcc.Interval(
        id='interval-component',
        interval=10*1000,  # in milliseconds (10 seconds)
        n_intervals=0
    )
])
# Define callback to update the DataTable
@app.callback(
    [Output('data-table', 'data'),
     Output('query-table', 'data')],
    [Input('interval-component', 'n_intervals')]
)
def update_dashboard(n):
    try:
        # Fetch data for data-table and filter rows where 'column_name' is None
        df_table = fetch_data("SELECT * FROM logged_messages")
        
        query_table = fetch_data("SELECT user_id, message_text FROM logged_messages WHERE is_sensitive=True")
        
        return df_table.to_dict('records'), query_table.to_dict('records')

    except Exception as e:
        print(f"Error in update_dashboard callback: {str(e)}")
        return [],[]  # Return empty list in case of error

if __name__ == '__main__':
    app.run_server(debug=True)
