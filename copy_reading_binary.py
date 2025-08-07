import psycopg2
import fitz  # PyMuPDF
from PIL import Image
import io
from dotenv import load_dotenv
import os
from docx import Document
from Image_extraction_tesseract import extract_text_from_image
from pdf_extract import extract_images_from_pdf,extract_text_and_tables

# Load environment variables from a .env file
load_dotenv('db.env')

# Database configuration
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_HOST = os.getenv("DB_HOST")
DB_PASSWORD = os.getenv("DB_PASSWORD")

def read_file_binary_from_database(table_name, file_id, output_dir):
    conn = None
    cursor = None
    try:
        # Connect to the PostgreSQL database
        conn = psycopg2.connect(
            dbname=DB_NAME,
            user=DB_USER,
            host=DB_HOST,
            password=DB_PASSWORD
        )

        # Create a cursor object
        cursor = conn.cursor()

        # Construct the SQL query to select file_data and file_type based on file_id
        select_query = f"SELECT file_data, file_type FROM {table_name} WHERE id = %s;"

        # Execute the query with the file_id as parameter
        cursor.execute(select_query, (file_id,))
        
        # Fetch the result
        result = cursor.fetchone()
        if result:
            file_data, file_type = result

            # Process the file data based on its type
            if file_type == 'application/pdf':
                text_content = extract_text_from_pdf(file_data)
                output_file_path = save_file(file_data, file_id, "pdf", output_dir)
                images_text = extract_images_from_pdf(output_file_path,output_dir)
                if images_text:
                    return "\n".join([images_text,text_content])
                print(f"Text content from PDF file {file_id}:")
                #print(text_content)
                return text_content
            
            elif file_type == 'application/vnd.openxmlformats-officedocument.wordprocessingml.document':
                text_content = extract_text_from_word(file_data)
                output_file_path = save_file(file_data, file_id, "docx", output_dir)
                print(f"Text content from Word file {file_id}:")
                #print(text_content)
                return text_content

            elif file_type.startswith('image/'):
                output_file_path = save_file(file_data, file_id, file_type.split('/')[1], output_dir)
                process_image(file_data, file_type)
                text_content = extract_text_from_image(output_file_path)
                return text_content
            else:
                print(f"Unsupported file type: {file_type}")
        else:
            print(f"No file found with id {file_id} in table {table_name}")

    except psycopg2.Error as e:
        print(f"Error reading binary file from database: {e}")

    finally:
        # Close cursor and connection if they were created
        if cursor:
            cursor.close()
        if conn:
            conn.close()
    return ""

def extract_text_from_pdf(file_data):
    # Convert memoryview to bytes if necessary
    if isinstance(file_data, memoryview):
        file_data = file_data.tobytes()
        
    # Assume file_data is bytea representing a PDF file
    text_content = ""
    pdf_document = fitz.open(stream=file_data, filetype="pdf")
    
    for page_num in range(len(pdf_document)):
        page = pdf_document.load_page(page_num)
        text_content += page.get_text()

    return text_content

def extract_text_from_word(file_data):
    # Convert memoryview to bytes if necessary
    if isinstance(file_data, memoryview):
        file_data = file_data.tobytes()

    # Load the DOCX file from the bytes
    doc = Document(io.BytesIO(file_data))
    
    # Extract text from the DOCX file
    text_content = "\n".join([para.text for para in doc.paragraphs])
    return text_content

def process_image(file_data, file_type):
    # Convert memoryview to bytes if necessary
    if isinstance(file_data, memoryview):
        file_data = file_data.tobytes()
    
    # Process the image data
    image = Image.open(io.BytesIO(file_data))
    

def save_file(file_data, file_id, file_extension, output_dir):
    # Ensure the output directory exists
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # Create the output file path
    output_file_path = os.path.join(output_dir, f"{file_id}.{file_extension}")
    
    # Write the file data to the output file
    with open(output_file_path, 'wb') as output_file:
        output_file.write(file_data)
    
    print(f"Saved file with ID {file_id} to {output_file_path}")
    return output_file_path

# # Example usage: Provide the table_name and file_id you want to retrieve
# table_name_to_read_from = "Files"  # Adjust with your actual table name
# file_id_to_read = 10  # Adjust with your actual file_id
# output_directory = "/output_files"  # Directory to save the files
# read_file_binary_from_database(table_name_to_read_from, file_id_to_read, output_directory)