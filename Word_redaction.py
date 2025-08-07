import nlp
from nlp import sensitive_PII_data
import re
import cv2
import pytesseract
from docx import Document
import os
import zipfile
import tempfile
import shutil
from lxml import etree
import traceback

def extract_text_from_image(image_path):
    def ocr_image(image):
        gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        result = pytesseract.image_to_string(gray_image, config='--psm 6')
        return result
    
    image = cv2.imread(image_path)
    result = ocr_image(image)
    print(f"OCR result for {image_path}: {result}")  # Debug statement
    return result

def is_sensitive_image(extracted_text):
    print(f"Checking sensitivity for extracted text: {extracted_text}")  # Debug statement
    return nlp.tag_message(extracted_text)

def redact(message):
    sensitive_data = sensitive_PII_data(message)
    sorted_sensitive_data = sorted(sensitive_data, key=len, reverse=True)
    redacted_message = message

    pattern_slashes = re.compile(r'\b[A-Z]{2}/[0-9]{2}/[0-9]{3}/[0-9]{6}\b')
    pattern_no_slashes = re.compile(r'\b[A-Z]{2}\s?[0-9]{2}\s?[0-9]{3}\s?[0-9]{6}\b')
    pattern_ABC = re.compile(r'\b[A-Z]{3}-?[0-9]{7}\b')

    redacted_message = pattern_slashes.sub(lambda x: 'X' * len(x.group()), message)
    redacted_message = pattern_no_slashes.sub(lambda x: 'X' * len(x.group()), redacted_message)
    redacted_message = pattern_ABC.sub(lambda x: 'X' * len(x.group()), redacted_message)

    for PII in sorted_sensitive_data:
        redacted_message = re.sub(re.escape(PII), 'X' * len(PII), redacted_message)
    
    return redacted_message

def extract_images_from_docx(docx_path, extract_to):
    with zipfile.ZipFile(docx_path, 'r') as zip_ref:
        zip_ref.extractall(extract_to)

def redact_word(input_word_path, output_path):
    with open(input_word_path, 'rb') as file:
        doc = Document(file)
    
    with tempfile.TemporaryDirectory() as tempdir:
        media_extract_path = os.path.join(tempdir, 'extracted_media')
        
        # Ensure the media folder exists
        media_folder = os.path.join(media_extract_path, 'word', 'media')
        os.makedirs(media_folder, exist_ok=True)
        image_redactions = {}
        
        # Extract media files from the Word document
        with zipfile.ZipFile(input_word_path, 'r') as docx_zip:
            docx_zip.extractall(media_extract_path)
        
        # Redact text in paragraphs
        for paragraph in doc.paragraphs:
            redacted_text = redact(paragraph.text)
            # if redacted_text != paragraph.text:
            paragraph.text = redacted_text
        
        # Redact text in tables
        for table in doc.tables:
            for row in table.rows:
                for cell in row.cells:
                    redacted_text = redact(cell.text)
                    if redacted_text != cell.text:
                        cell.text = redacted_text
        
        # Process images in the media folder
        if os.path.exists(media_folder):
            for image_name in os.listdir(media_folder):
                image_path = os.path.join(media_folder, image_name)
                print(f"Processing image: {image_path}")

                extract_images_text = extract_text_from_image(image_path)
                
                if is_sensitive_image(extract_images_text):
                    print(f"Sensitive image detected: {image_name}")
                    try:
                        os.remove(image_path)
                    except Exception as e:
                        print(e,"\n")
                        traceback.print_exc()
                    image_redactions[image_name] = 'redacted'
                else:
                    print(f"Non-sensitive image detected: {image_name}")
                    doc.add_picture(image_path)
                    doc.save(output_path)
                    image_redactions[image_name] = 'not redacted'
        try:
            doc.save(output_path)
        except Exception as e:
            print(e)
            traceback.print_exc()
            
    
# if __name__ == "__main__":
#     input_word_path = 'C:\\Users\\kevin\\Downloads\\test7.docx'
#     media_extract_path = 'C:\\Users\\kevin\\Downloads\\extracted_media2'
#     #output_word_path = 'C:\\Users\\kevin\\Desktop\\output\\output_redacted34.docx'
#     output_word_path2 = 'C:\\Users\\kevin\\Desktop\\output\\output_redacted7.docx'


#     with open(input_word_path, 'rb') as file:
#         doc = Document(file)
# redact_word(input_word_path,output_word_path2)