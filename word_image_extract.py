from docx import Document
import os
from PIL import Image
from Image_extraction_tesseract import extract_text_from_image
import nlp
from Image_extraction_tesseract import extract_text_from_image
from face_blur import blur

def extract_images_from_word(path):
    doc = Document(path)
    img_text = []
    
    # Ensure the output folder exists
    if not os.path.exists('tempstore'):
        os.makedirs('tempstore')
    
    for i, rel in enumerate(doc.part.rels):
        rel = doc.part.rels[rel]
        
        if 'image' in rel.target_ref:
            img = rel.target_part.blob
            img_extension = rel.target_part.content_type.split('/')[-1]
            img_name = f'image_{i}.{img_extension}'
            img_path = os.path.join('tempstore', img_name)
            blur(img)
            # Save the image file first
            with open(img_path, 'wb') as f:
                f.write(img)
            
            print(f'Saved: {img_path}')
            
            # Now extract text from the saved image
            text = extract_text_from_image(img_path)
            img_text.append(text)
            
    for file in os.listdir('tempstore'):
            filepath= os.path.join('tempstore', file)
            os.remove(filepath)
            print(f'deleted {file}')
            
    os.removedirs('tempstore')

    return "\n".join(img_text)
        
# Example usage
# text=extract_images_from_word(r'/Users/susenavenkateshnathan/Internship 2024/Testing/aadhar2.docx')
# text_ext = "\n".join(text)
# print(nlp.tag_message(text_ext)) 