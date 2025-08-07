import pandas as pd
from database_connection import get_db_connection

def fetch_data(query):
    conn = get_db_connection()
    df = pd.read_sql(query, conn)
    conn.close()
    return df
