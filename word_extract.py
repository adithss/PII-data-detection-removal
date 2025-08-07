'''
This module provides functions to extract text from word documents.
'''

from docx import Document

# Function to extract text from the document
def extract_text_from_word(file_path):
    extracted_text = []
    doc = Document(file_path)  # Load the document from the file path

    # Extract text from paragraphs
    for paragraph in doc.paragraphs:
        extracted_text.append(paragraph.text)

    # Extract text from tables
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                extracted_text.append(cell.text)

    return extracted_text, doc


# # Extract text from the document
# extracted_text = extract_text_from_word('../AADHAR TEST.docx')

# # Print the extracted text
# for text in extracted_text:
#     print(text)