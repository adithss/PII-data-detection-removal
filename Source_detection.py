import re
from source_code_patterns import code_patterns_dictionary
import importlib
import os
from selected_languages import selected_languages


def select_languages(languages):
    patterns_to_iterate = []
    for lang in languages:
        if lang in code_patterns_dictionary:
            patterns_to_iterate.extend(code_patterns_dictionary[lang])
        else:
            print(f"No patterns found for language '{lang}'")
    return patterns_to_iterate

def dynamic_import(module_name, module_path):
    if os.path.exists(module_path):
        spec = importlib.util.spec_from_file_location(module_name, module_path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module
    else:
        raise FileNotFoundError(f"Module {module_path} not found.")


def contains_source_code(message_text):
    
    keyword_density_threshold = 0.4
    lines = message_text.split("\n")
    keyword_count = 0.0
    words = []
    patterns_to_check = select_languages(selected_languages)
    for line in lines:
        words = words + line.split()
    total_words = len(words)
    print(words)
    for word in words:
            if any(re.fullmatch(pattern, word) for pattern in patterns_to_check):
                keyword_count += 2
            # Check for common syntax elements
            if re.search(r"(//|==|__|\+=|\-=|\*=|/=|%=|!=|>=|<=|&&|\|\||<<|>>|[{}()\[\]=;:+\-*%&|^~!,:])", word):
                keyword_count += 0.75 
    print(total_words," ",keyword_count)
    keyword_density_word = keyword_count/total_words if total_words>0 else 0
    print(keyword_density_word)
    return keyword_density_word > keyword_density_threshold


if __name__ == "__main__":
    message_text1 = r""" from docx import Document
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

    """
    message_text2 ="""Is this the real life? Is this just fantasy?
    Caught in a landslide, no escape from reality 
    Open your eyes, look up to the skies and see
    I'm just a poor boy, I need no sympathy if def return public private
    Because I'm easy come, easy go, little high, little low
    Any way the wind blows doesn't really matter to me, to me """

    #Copied Python pattens to check
    patterns_to_check = ['\\b(public|private|protected)?\\s*(abstract\\s+)?\\s*class\\s+\\w+\\s*(extends\\s+\\w+\\s*)?(implements\\s+\\w+\\s*)?\\s*{', '\\b(public|private|protected)?\\s*(static\\s+)?\\s*\\w+\\s+\\w+\\s*\\(.*?\\)\\s*{', '\\bimport\\s+[\\w\\.]+\\s*;', '\\bint\\b', '\\bfloat\\b', '\\bdouble\\b', '\\bboolean\\b', '\\bchar\\b', '\\bnew\\b', '\\breturn\\b', '\\bvoid\\b', '\\bstatic\\b', '\\bfinal\\b', '\\bthis\\b', '\\bextends\\b', '\\bimplements\\b', '\\bif\\s*\\(.*?\\)\\s*{', '\\belse\\s*{', '\\bfor\\s*\\(.*?\\)\\s*{', '\\bwhile\\s*\\(.*?\\)\\s*{', '\\bswitch\\s*\\(.*?\\)\\s*{', '\\bcase\\s+.*?:', 'System\\.out\\.println\\b', '\\bdef\\b', '\\bclass\\b', '\\bimport\\b', '\\bfrom\\b', '\\bself\\b', '\\bTrue\\b', '\\bFalse\\b', '\\bNone\\b', '\\band\\b', '\\bor\\b', '\\bif\\b', '\\belif\\b', '\\belse\\b', '\\bfor\\b', '\\bin\\b', '\\bwhile\\b', '\\btry\\b', '\\bexcept\\b', '\\bprint\\b', '\\breturn\\b', '\\bfunction\\b', '\\bconst\\b', '\\blet\\b', '\\bvar\\b', '\\breturn\\b', '\\bawait\\b', '\\basync\\b', '\\bthrow\\b', '\\btry\\b', '\\bcatch\\b', '\\bvoid\\b', '\\bstruct\\b', '\\bunion\\b', '\\btypedef\\b', '\\benum\\b', '\\bsizeof\\b', '\\bprintf\\b', '\\bscanf\\b', '\\bmalloc\\b', '\\bfree\\b']

    print(contains_source_code(message_text1))
    print("\n")
    print(contains_source_code(message_text2))