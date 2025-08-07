'''
Contains three functions: 
    - detect_sensitive_data
    - tag_data(message):
    - tag_message
    
The above functions are used to detect and process sensitive PII in messages.
'''

from sensitive_PII_patterns_keywords import sensitive_patterns, sensitive_keywords
from preprocess import preprocess_text

def detect_sensitive_data(text):
    
    ''' 
    This function detects sensitive data by iterating through RegEx Patterns.
    The RegEx Patterns are stored in a dictionary. 
    '''
    
    detected_keywords = []
    detected_data = {}

    # # Identify relevant keywords in the text
    # for keyword in sensitive_keywords:
    #     if keyword in text.lower():
    #         detected_keywords.append(keyword)
    #         detected_data[keyword] = []

    # # If keywords are detected, search patterns based on keywords
    # if detected_keywords:
    #     for keyword in detected_keywords:
    #         patterns = sensitive_patterns.get(keyword, [])
    #         for pattern in patterns:
    #             matches = pattern.findall(text)
    #             if matches:
    #                 detected_data[keyword].extend(matches)
             
    # if len(detected_keywords)==0:
    #     # If no keywords are detected, search all patterns directly
        
    for label, patterns in sensitive_patterns.items():
        detected_data[label] = []
        for pattern in patterns:
            matches = pattern.findall(text)
            if matches:
                detected_data[label].extend(matches)

    return detected_data

def tag_data(message):
    '''
    This function returns sensitve data in a message as a dictionary.
    It uses the preprocessed message and checks inside the preprocessed message
    '''
    # Preprocess text
    preprocessed_message = preprocess_text(message)
    # Detect sensitive data
    sensitive_data = detect_sensitive_data(preprocessed_message)  
    return sensitive_data

def tag_message(message):
    '''
    This function checks if a message has sensitive info.
    If there is sensitive data the Boolean True is returned.
    '''
    sensitive_data = tag_data(message)
    for label, sensitive_data in sensitive_data.items():
        sensitive_data=list(set(sensitive_data))
        if len(sensitive_data)!=0:
            return True
        
    return False
    