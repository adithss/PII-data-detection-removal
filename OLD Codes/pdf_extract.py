'''
This module contains functions for extracting text and tables from pdfs and documents.
'''

import fitz  # PyMuPDF
import pdfplumber


def extract_text_pymupdf(file_path):
    text = ''
    document = fitz.open(file_path)
    for page_num in range(len(document)):
        page = document.load_page(page_num)
        text += page.get_text() or ''
    return text

def extract_tables_pdfplumber(file_path):
    tables = []
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            page_tables = page.extract_tables()
            tables.extend(page_tables)
    return tables

def extract_text_and_tables(file_path):
    text = extract_text_pymupdf(file_path)
    tables = extract_tables_pdfplumber(file_path)
    return text, tables

# Example usage
# file_path = r'../PDF Extract Test.pdf'
# text, tables = extract_text_and_tables(file_path)

# print("Extracted Text:")
# print(text)

# print("\nExtracted Tables:")
# for table in tables:
#     for row in table:
#         print(row)
