from docx import Document
import os
from PIL import Image
from Image_extraction_tesseract import extract_text_from_image

def extract_images_from_word(path, output_folder):
    doc = Document(path)
    img_text = []
    
    # Ensure the output folder exists
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
    
    for i, rel in enumerate(doc.part.rels):
        rel = doc.part.rels[rel]
        
        if 'image' in rel.target_ref:
            img = rel.target_part.blob
            img_extension = rel.target_part.content_type.split('/')[-1]
            img_name = f'image_{i}.{img_extension}'
            img_path = os.path.join(output_folder, img_name)
            
            # Save the image file first
            with open(img_path, 'wb') as f:
                f.write(img)
            
            print(f'Saved: {img_path}')
            
            # Now extract text from the saved image
            text = extract_text_from_image(img_path)
            img_text.append(text)
    print(img_text)
        
# Example usage
extract_images_from_word(r'/Users/susenavenkateshnathan/Internship 2024/Testing/aadhar2.docx', r'gmail/attachments')
