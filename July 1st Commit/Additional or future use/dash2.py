from sqlalchemy import create_engine, MetaData, Table
import numpy as np
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv('db.env')

# Database configuration
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER") # Ensure this is in your .env file


# SQLAlchemy connection string
DATABASE_URL = f"postgresql://{DB_USER}@localhost/{DB_NAME}"
engine = create_engine(DATABASE_URL)
connection = engine.connect()
metadata= MetaData()
logged_messages= Table('logged_messages', metadata, autoload=True)