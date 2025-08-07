'''
Contains three functions: 
    - detect_sensitive_data
    - tag_data(message):
    - tag_message
    
The above functions are used to detect and process sensitive PII in messages.
'''

from sensitive_PII_patterns_keywords import sensitive_patterns, sensitive_keywords
from preprocess import preprocess_text
from itertools import chain
import importlib.util
import os

def detect_sensitive_data(text):
    ''' 
    This function detects sensitive data by iterating through RegEx Patterns.
    The RegEx Patterns are stored in a dictionary. 
    '''
    detected_keywords = []
    detected_data = {}

    # Identify relevant keywords in the text
    for keyword in sensitive_keywords:
        if keyword in text.lower():
            detected_keywords.append(keyword)
            detected_data[keyword] = set()  # Use a set instead of a list
    
    print(detected_data)
    # Track patterns that have been checked
    checked_patterns = set()

    used_indices = set() # to keep track of all the indices that have been matched from the message text
    # If keywords are detected, search and remove patterns based on keywords
    if detected_keywords:
        for keyword in detected_keywords:
            patterns = sensitive_patterns.get(keyword, [])
            checked_patterns.update(patterns)  # Add all patterns for the keyword to checked_patterns
            for pattern in patterns:
                for match in pattern.finditer(text):
                    match_start,match_end = match.span()
                    if not any(i in used_indices for i in range(match_start, match_end)):
                        detected_data[keyword].add(match.group()) # Use add() instead of extend() to add unique matches to the set
                        used_indices.update(range(match_start, match_end))

    # Search all patterns not associated with detected keywords
    for label, patterns in sensitive_patterns.items():
        if label not in detected_keywords:
            detected_data[label] = set()  # Use a set instead of a list
            for pattern in patterns:
                if pattern not in checked_patterns:
                    for match in pattern.finditer(text):
                        match_start ,match_end = match.span()
                        if not any(i in used_indices for i in range(match_start, match_end)):
                            detected_data[label].add(match.group())
                            used_indices.update(range(match_start, match_end))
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

def sensitive_PII_data(message):
    
    sensitive_data = tag_data(message)
    sensitive_PII_list= []
    
    for label, data_set in sensitive_data.items():
        data_list = list(data_set)
        if len(data_list) != 0:
            sensitive_PII_list.append(data_list)
    
    # Flatten the list of lists
    return list(chain.from_iterable(sensitive_PII_list))

def tag_message(message):
    '''
    This function checks if a message has sensitive info.
    If there is sensitive data the Boolean True is returned.
    '''
    sensitive_PII_list = sensitive_PII_data(message)
    
    if sensitive_PII_list:
        return True
        
    return False

def dynamic_import(module_name, module_path):
    if os.path.exists(module_path):
        spec = importlib.util.spec_from_file_location(module_name, module_path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module
    else:
        raise FileNotFoundError(f"Module {module_path} not found.")


# Now you can use patterns_to_check in your functions
def tag_code(message):
    '''
    Checks if a message has code source code
    '''
    from pattern_source_code import contains_source_code
    return contains_source_code(message)


# print("^"*10)
# text = "pan is BNZAA2318J"
# print(preprocess_text(text))
# print(detect_sensitive_data(preprocess_text(text)))