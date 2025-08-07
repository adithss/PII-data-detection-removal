import re
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from fuzzywuzzy import process, fuzz
from sensitive_PII_patterns_keywords import sensitive_keywords_correction

nltk.download('punkt')
nltk.download('wordnet')
nltk.download('stopwords')

# Initialize Lemmatizer
lemmatizer = WordNetLemmatizer()

# Define additional domain-specific stopwords
domain_specific_stopwords = {'card', 'number', 'no', 'id'}

# Combine standard and custom stopwords
stop_words = set(stopwords.words('english')).union(domain_specific_stopwords)
# Remove specific words from stop_words set
words_to_remove = {'a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z',
                   'F', 'G', 'B', 'Y', 'C', 'Z', 'V', 'H', 'Q', 'K', 'J', 'A', 'T', 'M', 'X', 'D', 'W', 'I', 'U', 'S', 'N', 'L', 'P', 'R', 'O', 'E'}
stop_words -= words_to_remove

def correct_spelling(text):
    '''
    This function is used to correct the spelling of keywords if present in order 
    to effectively perform keyword searching.
    '''
    corrected_words = []
    for word in text.split():
        corrected = False
        for sensitive_keyword, variations in sensitive_keywords_correction.items():
            if word in variations:
                corrected_words.append(sensitive_keyword)
                corrected = True
                break
        if not corrected:
            # Fuzzy matching with a threshold of 90 (adjust as needed)
            closest_match = process.extractOne(word.lower(), list(sensitive_keywords_correction.keys()), scorer=fuzz.partial_ratio)
            if closest_match and closest_match[1] >= 80:  # Adjust threshold as needed
                if "@" in word or "." in word:  
                    corrected_words.append(word)
                else:
                    corrected_words.append(closest_match[0])
            else:
                corrected_words.append(word)
    return ' '.join(corrected_words)

def insert_spaces_around_special_characters(text):
    '''
    This function inserts spaces around special characters that are adjacent to 
    alphanumeric or numeric data.
    '''
    # Pattern to match special characters adjacent to alphanumeric/numeric data, excluding @ and .
    pattern = r'(\d)([^@.\w\s])|([^@.\w\s])(\d)'

    # Replace with space-padded special characters
    spaced_text = re.sub(pattern, r'\1 \2\3 \4', text)
    
    return spaced_text

def preprocess_text(text):
    '''
    This function is used to preprocess the text.
    
    Steps of working:
    
    
        1. Inserts spaces around special characters adjacent to alphanumeric/numeric data
        
        2. Substitutes punctuations
        
        3. Tokenizes the text
        
        4. Uses lemmatizer to convert the token to its root word.
        
        5. Checks if root-word belongs to stopwords list and removes the root-word if present in list.
        
        6. Joins the tokens back.
        
        7. Returns the preprocessed text.
    '''
    # Lowercase conversion
    #text = text.lower()
    
    # Insert spaces around special characters
    text = insert_spaces_around_special_characters(text)
    #print("Text with spaces around special characters:", text)
    
    # Remove punctuation except "@" and "."
    text = re.sub(r'[^\w\s@.-/+]', '', text)
    #print("Text with removed punctuation:", text)

    # Tokenization with email address recognition
    tokens = re.findall(r'\b[\w.-]+@[\w.-]+\b|\b\w+\b', text)
    #print("Tokens:", tokens)
    
    # Adjust tokens to split alphanumeric sequences without spaces
    adjusted_tokens = []
    for token in tokens:
        # If a token starts with a stop word, split it by the stop word
        for stopword in stop_words:
            if token.startswith(stopword):
                split_token = token.split(stopword, 1)
                adjusted_tokens.extend([stopword] + [part.strip() for part in split_token if part.strip()])
                break
        else:
            adjusted_tokens.append(token)
    #print("Adjusted tokens:", adjusted_tokens)
    
    # Remove stopwords and lemmatize
    filtered_tokens = [lemmatizer.lemmatize(word) for word in adjusted_tokens if word.lower() not in stop_words]
    #print("Filtered tokens after removing stopwords:", filtered_tokens)
    
    # Join the tokens back into a single string
    preprocessed_text = ' '.join(filtered_tokens)
    #print("Preprocessed text after joining tokens:", preprocessed_text)
    
    # Spelling correction
    preprocessed_text = correct_spelling(preprocessed_text)
    #print("Text after spelling correction:", preprocessed_text)

    return preprocessed_text

# text = "Hi My name isisabelle@gmail.com"
# preprocessed_text = preprocess_text(text)
# print("Final preprocessed text:", preprocessed_text)