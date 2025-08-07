import fitz # PyMuPDF
import logging
from redact import redact
 
# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def redact_pdf(doc, output_path):
    """
    Redacts sensitive keywords in a PDF file and saves the redacted file to a new path.
    
    :param input_path: Path to the input PDF file.
    :param output_path: Path to save the redacted PDF file.
    """
    try:
        # Open the redact PDF document
        doc_op = fitz.open()
        
        # Iterate through the pages of the document
        for page_num in range(len(doc.pages)):
            page = doc[page_num]
            
            # Extract text from the page
            page_text = page.get_text()
            
            # Redact the page text
            redacted_page_text = redact(page_text)
            
            doc_op.insert_page(page_num, text=redacted_page_text)
   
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