import pandas as pd
import io
from fetch_data import fetch_data
from copy_reading_binary import read_file_binary_from_database
from key_value import get_sensitive_pattern_type

def get_file_pattern_type():
    query = ("""SELECT files.id,files.file_type
                FROM files INNER JOIN logged_messages ON
                logged_messages.file_id=files.id
                WHERE logged_messages.is_sensitive = True""")
    df_files = fetch_data(query)
    output_dir = "C:\\Users\\Dell\\Desktop\\n2"# temporary directory for testing CHANGE DURING WORKING
    df_files['sensitive_pattern'] = None
    #print(df_files)
    for index,row in df_files.iterrows():
        file_id = row['id']
        result = read_file_binary_from_database("files",file_id,output_dir)
        print("^^^^^",result)
        pattern = get_sensitive_pattern_type(result)
        df_files.at[index, 'sensitive_pattern'] = pattern
        file_type = row['file_type']
        if file_type in mime_type_keys:
            df_files.at[index,'sensitive_pattern'] = 'Source code'
    return df_files

def delete_file():
    temp_dir = "C:\\Users\\anand\\PII-data-detection-removal\\PII-data-detection-removal\\temp_dir"

mime_type_keys = ['py', 'c', 'cpp', 'java', 'js', 'html', 'css', 'xml', 'rb', 'php',
                   'sh', 'pl', 'sql', 'md', 'yaml', 'yml', 'ini', 'go', 'rs', 'd', 
                  'scala', 'kt', 'swift', 'lisp', 'pas', 'for', 'm', 'hs', 'tcl', 'lua']

print(get_file_pattern_type())



