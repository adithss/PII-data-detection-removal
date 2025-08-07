import pandas as pd
from fetch_data import fetch_data
from sensitive_PII_patterns_keywords import sensitive_patterns, sensitive_keywords
from database_connection import get_db_connection
import nlp
from Source_detection import contains_source_code

# CREATE TABLE sensitive_pattern
# (
# timestamp timestamp without time zone,
# user_name varchar(200),
# sensitive_pattern
# );
# Also create unique constraint with pair of columns user_name and time stamp

def insert_into_sensitive_pattern():
    pattern_query = '''SELECT Logged_messages.timestamp, slackusers.user_name, Logged_messages.message_text,Logged_messages.is_sensitive FROM Logged_messages
                        right JOIN slackusers ON slackusers.slack_user_id = Logged_messages.user_id
                        WHERE Logged_messages.user_id IS NOT NULL 
                        AND Logged_messages.user_id != '' 
                        AND Logged_messages.message_text IS NOT NULL 
                        AND Logged_messages.message_text != ''
                        AND Logged_messages.file_id is NULL
                        AND is_sensitive=True'''
    df_patterns = fetch_data(pattern_query)
    df_patterns['message_text'] = df_patterns['message_text'].astype(str)
    print("#"*10)
    print(df_patterns)
    print("#"*10)

    df_patterns['Sensitive_pattern'] = df_patterns['message_text'].apply(get_sensitive_pattern_type)
    df_patterns = df_patterns[df_patterns['message_text'] != '']
    print(df_patterns)
    insert_data(df_patterns)

def get_sensitive_pattern_type(message):
    detected_data = nlp.tag_data(message)
    print(detected_data)
    for label in detected_data.keys():
        if detected_data[label]:
            print(label)
            return label
    if contains_source_code(message):
        return "Source code"
        
        # elif contains_source_code(message):
        #     return "Source code"


def insert_data(df):
    conn = get_db_connection()
    with conn.cursor() as cursor:
        for index, row in df.iterrows():
            insert_query = ('''
                INSERT INTO sensitive_pattern (timestamp ,user_name,sensitive_pattern)
                VALUES (%s, %s, %s)
                ON CONFLICT (timestamp ,user_name )
                DO NOTHING
            ''')
            cursor.execute(insert_query,(row['timestamp'], row['user_name'], row['Sensitive_pattern']))
            conn.commit()


#insert_into_sensitive_pattern()