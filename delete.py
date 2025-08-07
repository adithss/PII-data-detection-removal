import psycopg2
from psycopg2 import sql

# Database connection parameters
conn_params = {
    'dbname': 'login',  # Connect to the 'login' database
    'user': 'Anjith',
    'password': 'Iameditor2.0',
    'host': 'slacl-pii.ctq2ogckmlm7.eu-north-1.rds.amazonaws.com',
    'port': '5432',
    'sslmode': 'disable' if 'USE_SSL' == 'false' else 'require'  # Handle SSL mode
}

# List of databases to delete
databases_to_delete = [
    'dbtest1_gmailkcom'
    'adiths292_gmailkcom',
    'adithsasidharan_outlookkcom',
    'anjith123_gmailkcom',
    'anjithsaju123445_gmailkcom',
    'anjithsaju12344_gmailkcom',
    'anjithsaju123_gmailkcom',
    'anjithsaju1445_gmailkcom',
    'anjithsaju15_gmailkcom',
    'anjithsaju299_gmailkcom',
    'anjithsaju_gmailkcom',
    'chriswin_gmailkcom',
    'dbtest1_gmailkcom',
    'hello123_gmailkcom',
    'integ142_gmailkcom',
    'kevinpeterp4_gmailkcom',
    's26770796_gmailkcom',
    'samplemail030103_gmailkcom',
    'sus_mailkcom',
    'test_mailkcom',
    'u64878382_gmailkcom'
]

try:
    # Connect to PostgreSQL
    conn = psycopg2.connect(**conn_params)
    conn.autocommit = True  # Enable autocommit mode to execute DROP DATABASE commands
    cursor = conn.cursor()

    # Iterate over the list of databases and delete each one
    for db_name in databases_to_delete:
        try:
            cursor.execute(sql.SQL("DROP DATABASE IF EXISTS {}").format(sql.Identifier(db_name)))
            print(f"Database '{db_name}' deleted successfully.")
        except psycopg2.Error as e:
            print(f"Error deleting database '{db_name}': {e}")

except psycopg2.Error as e:
    print(f"Error connecting to PostgreSQL: {e}")
finally:
    if cursor:
        cursor.close()
    if conn:
        conn.close()
