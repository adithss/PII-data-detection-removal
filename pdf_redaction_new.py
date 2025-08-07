import fitz # PyMuPDF
import logging
from redact import redact
from Image_extraction_tesseract import extract_text_from_image
from nlp import tag_message,tag_code
import tempfile
import os

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def redact_pdf(doc_path, output_path):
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
            page_text = page.get_text()

            #extract all the images of that particular page
            image_list = page.get_images(full=True)
            if image_list:
                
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
                            y1 = y1 - y0 + 50
                            y0 = 10
                            #print("run 1")
                        run += 1
                        page_op.insert_image(fitz.Rect(x0, y0+current_height, x1, y1+current_height), stream=image_bytes)

                        current_height = y1 + 20
                    os.remove(image_temp_file_path)

            # Redact the page text
            redacted_page_text = redact(page_text)
            text_position = (x0 , current_height)
            page_op.insert_text(text_position, redacted_page_text, fontsize=12, fontname="helv")
        
   
        doc_op.save(output_path)
        doc_op.close()
        
        logging.info(f'Redacted PDF saved to: {output_path}')
    except Exception as e:
        logging.error(f'Error during redaction process for')
        raise



# # Example usage
# if __name__ == "__main__":
#     # Paths to input and output PDF files
#     input_pdf_path = '../Aadhar_test.pdf'
#     text, tables, doc = extract_text_and_tables(input_pdf_path)
#     redacted_pdf_path = '../output2.pdf'

#     # Redact the sensitive data
#     try:
#         redact_pdf(doc, redacted_pdf_path)
#     except Exception as e:
#         logging.error(f'Failed to redact PDF: {e}')