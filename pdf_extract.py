'''
This module contains functions for extracting text and tables from pdfs and documents.
'''

import fitz  # PyMuPDF
import pdfplumber
import os
from Image_extraction_tesseract import extract_text_from_image

def extract_text_pymupdf(file_path):
    text = ''
    document = fitz.open(file_path)
    for page_num in range(len(document)):
        page = document.load_page(page_num)
        text += page.get_text() or ''
    return text, document

def extract_tables_pdfplumber(file_path):
    tables = []
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            page_tables = page.extract_tables()
            tables.extend(page_tables)
    return tables

def extract_text_and_tables(file_path):
    text, doc = extract_text_pymupdf(file_path)
    tables = extract_tables_pdfplumber(file_path)
    return text, tables, doc


def extract_images_from_pdf(file_path, output_folder):
    document = fitz.open(file_path)
    image_list = []
    all_image_text = []
    
    for page_num in range(len(document)):
        page = document.load_page(page_num)
        image_list += page.get_images(full=True)
    
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
    
    if not image_list:
        # No images found in the PDF
        return ""
    
    for image_index, img in enumerate(image_list):
        xref = img[0]
        base_image = document.extract_image(xref)
        image_bytes = base_image["image"]
        image_ext = base_image["ext"]
        image_filename = os.path.join(output_folder, f"image{image_index + 1}.{image_ext}")
        with open(image_filename, "wb") as image_file:
            image_file.write(image_bytes)
        
        # Extract text from the image file
        text = extract_text_from_image(image_filename)
        if text:
            all_image_text.append(text)
    
    # Combine all extracted image texts into a single string
    combined_image_text = " ".join(all_image_text)
    return combined_image_text

if __name__ == "__main__":
    file_path = "C:\\Users\\anand\\Downloads\\ipl.pdf"
    output_dir = "C:\\Users\\anand\\OneDrive\\Desktop\\my_test1"
    images = extract_images_from_pdf(file_path,output_dir)
    try:
        tables =[]
        text , tables = extract_text_and_tables(file_path)
    except Exception as e:
        print(f"*** exception {e} occurred")

    print('Extracted Images')
    print(images)

    print("Extracted Text:")
    print(text)

    print("\nExtracted Tables:")
    for table in tables:
        for row in table:
            print(row)