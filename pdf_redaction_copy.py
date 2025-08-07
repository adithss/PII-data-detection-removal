import fitz # PyMuPDF
import logging
from redact import redact
from Image_extraction_tesseract import extract_text_from_image
from nlp_copy import tag_message,tag_code
from io import BytesIO
import tempfile
import os
from tables_pdf_redact import redact_tables
import traceback


# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')


def redact_pdf(doc_path,output_path):

    #redacted pdf is stored here
    text_image_redacted_pdf = redact_text_images(doc_path,output_path)
    tables_pdf = redact_tables(doc_path)
    if tables_pdf:
        append_pdfs(tables_pdf,text_image_redacted_pdf,output_path)
    else:
        with open(output_path, 'wb') as temp_file:
            temp_file.write(text_image_redacted_pdf.getvalue())

def append_pdfs(pdf_bytes,text_redacted_pdf, pdf_path):
    # Read the PDF from bytes
    pdf_bytes_table = BytesIO(pdf_bytes)
    pdf_from_table = fitz.open(stream=pdf_bytes_table, filetype='pdf')
    
    # pdf_bytes_text = BytesIO(text_redacted_pdf)
    pdf_from_text = fitz.open(stream=text_redacted_pdf, filetype='pdf')

    
    # Create a new PDF to append the documents
    pdf_writer = fitz.open()
    
    # Add all pages from the first PDF
    pdf_writer.insert_pdf(pdf_from_text)
    
    # Add all pages from the second PDF (from bytes)
    pdf_writer.insert_pdf(pdf_from_table)
    
    # Save the combined PDF back to the original PDF path
    pdf_writer.save(pdf_path)
    pdf_writer.close()


def redact_text_images(doc_path, output_path):
    """
    Redacts sensitive keywords in a PDF file and saves the redacted file to a new path.
    
    :param input_path: Path to the input PDF file.
    :param output_path: Path to save the redacted PDF file.
    """
    image_list = []
    

    try:
        # Open the redact PDF document
        doc_op = fitz.open()
        
        #with tempfile.NamedTemporaryFile:
        document = fitz.open(doc_path)
        
        # Iterate through the pages of the document
        for page_num in range(len(document)):
            page = document.load_page(page_num)
            
            #List to contain the images from particular page
            image_list = []

            # Extract text from the page
            page_text = extract_text_without_tables(doc_path)
            
            #extract all the images of that particular page
            image_list = page.get_images(full=True)
            if image_list:
                print(image_list)
            page_op = doc_op.new_page()

            # to keep track images in page if run = 1 first image in page is to be inserted
            run = 1 

            #adjust the height where each image and text is inserted keeping it just below the
            #inserted image
            current_height = 0 

            for img in image_list:
                xref = img[0]
                base_image = document.extract_image(xref)
                image_bytes = base_image["image"]
                image_ext = base_image["ext"]

                with tempfile.NamedTemporaryFile(suffix="."+image_ext,delete=False) as image_temp_file:
                    image_temp_file.write(image_bytes)
                    image_temp_file_path = image_temp_file.name

                print(image_temp_file_path)
                # Extract text from the image file
                text = extract_text_from_image(image_temp_file_path)
                if not (tag_message(text) or tag_code(text)):

                    image_rect = page.get_image_rects(xref)[0]
                    x0, y0, x1, y1 = image_rect
                    if run == 1:
                        y1 = y1 - y0 + 20
                        y0 = 20
                        #print("run 1")
                    run += 1
                    page_op.insert_image(fitz.Rect(x0, y0+current_height, x1, y1+current_height), stream=image_bytes)

                    current_height = y1 + 20
                os.remove(image_temp_file_path)

            # Redact the page text
            redacted_page_text = redact(page_text)
            print(redacted_page_text)
            text_position = (20 , current_height)
            page_op.insert_text(text_position, redacted_page_text, fontsize=12, fontname="helv")
        
   
            pdf_stream = BytesIO()
            doc_op.save(pdf_stream)
            pdf_stream.seek(0) 
            return pdf_stream
                    
        logging.info(f'Redacted PDF saved to: {output_path}')
    except Exception as e:
        logging.error(f'Error during redaction process for\n:',e)
        raise

import pdfplumber

def extract_text_without_tables(pdf_path):
    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            # Extract tables and get their bounding boxes
            tables = page.find_tables()
            table_bboxes = [table.bbox for table in tables]
            
            # Extract text lines and filter out lines within table bounding boxes
            page_text = ""
            last_top = None  # Keep track of the last character's top position to detect line breaks
            
            for char in page.chars:
                if not any(bbox[0] <= char['x0'] <= bbox[2] and bbox[1] <= char['top'] <= bbox[3] for bbox in table_bboxes):
                    if last_top is not None and char['top'] != last_top:
                        page_text += "\n"  # Add line break if the top position changes
                    page_text += char['text']
                    last_top = char['top']
            
            text += page_text + "\n"
    return text


# text = extract_text_without_tables('file.pdf')
# print(text)

# Example usage
if __name__ == "__main__":
    # Paths to input and output PDF files
    input_pdf_path = "C:\\Users\\anand\\OneDrive\\Desktop\\AADHAR TEST.pdf"
    redacted_pdf_path = "C:\\Users\\anand\\OneDrive\\Desktop\\test\\sample.pdf"

    try:
        redact_pdf(input_pdf_path,redacted_pdf_path)
    except Exception as e:
        logging.error(f'Failed to redact PDF: {e}')
        traceback.print_exc()