import pandas as pd
import os
from fetch_data import fetch_data
from copy_reading_binary import read_file_binary_from_database
from key_value import get_sensitive_pattern_type
import shutil

def get_file_pattern_type():
    query = ("""SELECT files.id,files.file_type
                FROM files INNER JOIN logged_messages ON
                logged_messages.file_id=files.id
                WHERE files.is_sensitive = True""")
    df_files = fetch_data(query)
    print(df_files)
    output_dir = "./output_dir"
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
    delete_dir(output_dir)
    return df_files

def delete_dir(dir):#Because copy_reading_binary saves the files
    try:
        # Delete the entire directory and its contents
        shutil.rmtree(dir)
        print(f"Directory '{dir}' and its contents deleted successfully.")
    except Exception as e:
        print(f"Error deleting directory '{dir}': {e}")


mime_type_keys = ['py', 'c', 'cpp', 'java', 'js', 'html', 'css', 'xml', 'rb', 'php',
                   'sh', 'pl', 'sql', 'md', 'yaml', 'yml', 'ini', 'go', 'rs', 'd', 
                  'scala', 'kt', 'swift', 'lisp', 'pas', 'for', 'm', 'hs', 'tcl', 'lua']

#print(get_file_pattern_type())