import pandas as pd
import nlp

def spreadsheet_extract(filename):
    if filename.endswith('.csv'):
        data = pd.read_csv(filename)
        iterate_data(data)
        
    elif filename.endswith('.xlsx'):
        # data = pd.read_excel(filename)
        # iterate_data(data)
        excel = pd.ExcelFile(filename)
        sheets = excel.sheet_names
        
        for sheet in sheets:
            data = excel.parse(sheet)
            iterate_data(data)

def iterate_data(data):
    for index in range(data.shape[1]):
        contents = data.iloc[:,index]
        for content in contents:
            print(content)
            print(nlp.tag_message(str(content)))
             
    
spreadsheet_extract('/Users/susenavenkateshnathan/Internship 2024/PII-data-detection-removal/gmail/attachments/Project Records.xlsx')