from docx import Document
import re
import os
import cv2
import pytesseract
import tempfile
from docx.oxml.ns import qn
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

# Dummy NLP functions for demonstration (replace with actual implementations)
def sensitive_PII_data(text):
    return re.findall(r'\b[A-Z]{2}/[0-9]{2}/[0-9]{3}/[0-9]{6}\b', text)

def tag_message(text):
    return bool(sensitive_PII_data(text))

# Function to perform OCR on an image
def extract_text_from_image(image_path):
    def ocr_image(image):
        gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        result = pytesseract.image_to_string(gray_image, config='--psm 6')
        return result
    
    image = cv2.imread(image_path)
    result = ocr_image(image)
    print(f"OCR result for {image_path}: {result}")  # Debug statement
    return result

# Function to check if extracted text is sensitive
def is_sensitive_image(extracted_text):
    print(f"Checking sensitivity for extracted text: {extracted_text}")  # Debug statement
    return tag_message(extracted_text)

# Function to redact sensitive information in text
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

# Function to redact text in the document
def redact_text_in_document(doc):
    for paragraph in doc.paragraphs:
        redacted_text = redact(paragraph.text)
        for run in paragraph.runs:
            run.text = redacted_text

    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                redacted_text = redact(cell.text)
                cell.text = redacted_text

# Function to handle images in the document
def handle_images(doc, output_dir):
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    image_non_sensitive = []

    for rel in doc.part.rels.values():
        if "image" in rel.target_ref:
            img_part = doc.part.related_parts[rel.target_ref]
            img = img_part.blob
            img_extension = rel.target_part.content_type.split("/")[-1]
            img_name = f"image.{img_extension}"

            # Save the image file temporarily
            with tempfile.NamedTemporaryFile(suffix=f'.{img_extension}', delete=False) as temp_file:
                temp_file_path = temp_file.name
                with open(temp_file_path, "wb") as f:
                    f.write(img)

            # Extract text from the image file
            extracted_text = extract_text_from_image(temp_file_path)
            if is_sensitive_image(extracted_text):
                os.remove(temp_file_path)
                doc.part.drop_rel(rel.rId)
            else:
                image_non_sensitive.append(temp_file_path)
    
    # Insert non-sensitive images back into the document (for demonstration purposes, we will keep them as they are)
    for image_path in image_non_sensitive:
        # Here you can add the logic to insert non-sensitive images back into the document if needed
        pass

# Function to redact the document
def redact_document(doc, output_path):
    redact_text_in_document(doc)
    output_dir = os.path.dirname(output_path)
    handle_images(doc, output_dir)
    doc.save(output_path)

# Example usage
if __name__ == "__main__":
    input_word_path = "C:\\Users\\anand\\OneDrive\\Desktop\\AADHAR TEST.docx"
    output_word_path = "C:\\Users\\anand\\OneDrive\\Documents\\output_folder\\output_redacted_final.docx"

    with open(input_word_path, "rb") as file:
        doc = Document(file)

    redact_document(doc, output_word_path)