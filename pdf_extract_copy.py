import fitz  # PyMuPDF
import pdfplumber
import os
from Image_extraction_tesseract import extract_text_from_image
import pandas as pd



def extract_text_pymupdf(file_path):
    text = ''
    try:
        document = fitz.open(file_path)
        for page_num in range(len(document)):
            page = document.load_page(page_num)
            page_text = page.get_text("text", flags=fitz.TEXT_INHIBIT_SPACES | fitz.TEXT_PRESERVE_WHITESPACE)
            text += (page_text or '').encode('utf-8').decode('utf-8', 'ignore')
        return text,document
    except Exception as e:
        print(f"Error extracting text with PyMuPDF: {e}")
        return '',document


def extract_tables_pdfplumber(file_path):
    tables = []
    try:
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                page_tables = page.extract_tables()
                for table in page_tables:
                    # Convert each table to a DataFrame and append to the list
                    df = pd.DataFrame(table[1:], columns=table[0])
                    tables.append(df)
        return tables
    except Exception as e:
        print(f"Error extracting tables with pdfplumber: {e}")
        return []


def extract_text_and_tables(file_path):
    text, docs= extract_text_pymupdf(file_path)
    tables = extract_tables_pdfplumber(file_path)
    return text, tables ,docs

def extract_images_from_pdf(file_path, output_folder):
    try:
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
           # print("****\n",text,"\n*****")
            if text:
                all_image_text.append(text)
        
        # Combine all extracted image texts into a single string
        combined_image_text = " ".join(all_image_text)
        return combined_image_text
    except Exception as e:
        print(f"Error extracting images from PDF: {e}")
        return ""

# if __name__ == "__main__":
#     file_path = "C:\\Users\\anand\\Downloads\\ipl.pdf"
#     output_dir = "C:\\Users\\anand\\OneDrive\\Desktop\\my_test1"
#     images = extract_images_from_pdf(file_path,output_dir)
#     try:
#         tables =[]
#         text , tables = extract_text_and_tables(file_path)
#     except Exception as e:
#         print(f"*** exception {e} occurred")

#     print('Extracted Images')
#     print(images)

#     print("Extracted Text:")
#     print(text)

#     print("\nExtracted Tables:")
#     tables = extract_tables_pdfplumber(file_path)
#     for i, df in enumerate(tables):
#         print(f"Table {i+1}:")
#         print(df)