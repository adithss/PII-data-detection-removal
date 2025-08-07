from openpyxl import load_workbook
import nlp

# Load workbook
wb = load_workbook('/Users/susenavenkateshnathan/Internship 2024/PII-data-detection-removal/gmail/attachments/Sujasa Medical Bills.xlsx')

sheet_names = wb.sheetnames

# Iterate through sheets
for sheet_name in sheet_names:
    sheet = wb[sheet_name]
    print(f"Processing sheet: {sheet_name}")

    # Access cells, rows, or columns as needed
    for row in sheet.iter_rows(values_only=True):
        for cell in row:
            # Access cell value without formula
            if cell is not None:
                if nlp.tag_message(str(cell)):
                    print(cell)

    # Further processing or analysis based on your specific requirements
