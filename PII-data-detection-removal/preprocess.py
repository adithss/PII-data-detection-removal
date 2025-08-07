'''
This file provides functions to preprocess the incoming messages streams before
PII detection.

The functions present in this module are:
    - correct_spelling
    - preprocess_text
    
'''

import re
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from sensitive_PII_patterns_keywords import sensitive_keywords, sensitive_keywords_correction
from fuzzywuzzy import process,fuzz

nltk.download('punkt')
nltk.download('wordnet')
nltk.download('stopwords')

# Initialize Lemmatizer
lemmatizer = WordNetLemmatizer()

# Define additional domain-specific stopwords
domain_specific_stopwords = {'card','number','no'}

# Combine standard and custom stopwords
stop_words = set(stopwords.words('english')).union(domain_specific_stopwords)

def correct_spelling(text):
    
    '''
    This function is used to correct the spelling of keywords if present in order 
    to effectively perform keyword searching.
    '''
    
    corrected_words = []
    for word in text.split():
        corrected = False
        for sensitive_keyword, variations in sensitive_keywords_correction.items():
            if word.lower() in variations:
                corrected_words.append(sensitive_keyword)
                corrected = True
                break
        if not corrected:
            # Fuzzy matching with a threshold of 80 (adjust as needed)
            closest_match = process.extractOne(word.lower(), variations, scorer=fuzz.partial_ratio)
            if closest_match and closest_match[1] >= 90:  # Adjust threshold as needed
                corrected_words.append(closest_match[0])
            else:
                corrected_words.append(word)
    return ' '.join(corrected_words)

def preprocess_text(text):
    
    '''
    This function is used to preprocess the text.
    
    Steps of working:
    
        1. Converts all characters to lowercase
        
        2. Substitutes punctuations
        
        3. Tokenizes the text
        
        4. Uses lemmatizer to convert the token to its root word.
        
        5. Checks if root-word belongs to stopwords list and removes the root-word if present in list.
        
        6. Joins the tokens back.
        
        7. Returns the preprocessed text.
        
    '''
    
    # Lowercase conversion
    text = text.lower()
    
    # Remove punctuation except "@" and "."
    text = re.sub(r'[^\w\s@.]', '', text)
    
    # Tokenization with email address recognition
    tokens = re.findall(r'\b[\w.-]+@[\w.-]+\b|\b\w+\b', text)
    
    # Remove stopwords and lemmatize
    filtered_tokens = [lemmatizer.lemmatize(word) for word in tokens if word.lower() not in stop_words]
    
    # Join the tokens back into a single string
    preprocessed_text = ' '.join(filtered_tokens)
    
    # Spelling correction
    preprocessed_text = correct_spelling(preprocessed_text)

    return preprocessed_text

