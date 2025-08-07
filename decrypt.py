from PyPDF2 import PdfReader, PdfWriter
import os

def decrypt_pdf(input_pdf_path, output_pdf_path, password):
    try:
        file = PdfReader(input_pdf_path)

        if file.is_encrypted:
            if file.decrypt(password):
                out = PdfWriter()

                for idx in range(len(file.pages)):
                    page = file.pages[idx]
                    out.add_page(page)

                with open(output_pdf_path, "wb") as f:
                    out.write(f)

                print(f"File decrypted: {input_pdf_path} -> {output_pdf_path}")
            else:
                print(f"Failed to decrypt {input_pdf_path} with the provided password.")
        else:
            print(f"File already decrypted: {input_pdf_path}")
    except Exception as e:
        print(f"Error decrypting {input_pdf_path}: {e}")

def decrypt_files(directory, password):
    for filename in os.listdir(directory):
        if filename.endswith(".pdf"):
            input_pdf_path = os.path.join(directory, filename)
            output_pdf_path = input_pdf_path  # Overwrite the original file
            decrypt_pdf(input_pdf_path, output_pdf_path, password)
