from PyPDF2 import PdfReader, PdfWriter
import os

def encrypt_pdf(input_pdf_path, output_pdf_path, password):
    out = PdfWriter()
    file = PdfReader(input_pdf_path)
    num = len(file.pages)
    for idx in range(num):
        page = file.pages[idx]
        out.add_page(page)
    out.encrypt(password)
    with open(output_pdf_path, "wb") as f:
        out.write(f)
    print(f"Encrypted PDF saved to: {output_pdf_path}")

def encrypt_files():
    pdf_files_directory = r"C:\Users\abhig\OneDrive\Desktop\testing"

    script_dir = os.path.dirname(os.path.abspath(__file__))
    files_list_path = os.path.join(script_dir, "files_with_pii.txt")

    if not os.path.exists(files_list_path):
        print(f"Error: File '{files_list_path}' not found.")
        return

    output_dir = pdf_files_directory

    with open(files_list_path, "r") as file_list:
        for line in file_list:
            file_path = line.strip()
            full_file_path = os.path.join(pdf_files_directory, file_path)
            if os.path.exists(full_file_path):
                file_name = os.path.basename(full_file_path)
                encrypted_file_path = os.path.join(output_dir, f"{file_name}")
                encrypt_pdf(full_file_path, encrypted_file_path, "pass")
            else:
                print(f"File '{full_file_path}' not found. Skipping encryption.")

    print("Encryption process completed.")
