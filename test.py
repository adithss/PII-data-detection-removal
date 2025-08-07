import psycopg2
from flask import Flask

app = Flask(__name__)

DATABASE = {
    'dbname': 'Slack',
    'user': 'Anjith',
    'password': 'Iameditor2.0',
    'host': 'slacl-pii.ctq2ogckmlm7.eu-north-1.rds.amazonaws.com',  # Replace with your AWS RDS endpoint
    'port': '5432',
}

def connect_db():
    conn = psycopg2.connect(**DATABASE)
    return conn

@app.route('/')
def index():
    try:
        conn = connect_db()
        cur = conn.cursor()
        cur.execute('SELECT version()')
        db_version = cur.fetchone()[0]
        cur.close()
        conn.close()
        return f'Database version: {db_version}'
    except Exception as e:
        return f'Error connecting to database: {str(e)}'

if __name__ == '__main__':
    app.run(debug=True)
#psql -h slacl-pii.ctq2ogckmlm7.eu-north-1.rds.amazonaws.com -d Slack -U Anjith -W
