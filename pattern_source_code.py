import re
from source_code_patterns import code_patterns_dictionary
import importlib

def select_languages(languages):
    patterns_to_iterate = []
    for lang in languages:
        if lang in code_patterns_dictionary:
            patterns_to_iterate.extend(code_patterns_dictionary[lang])
        else:
            print(f"No patterns found for language '{lang}'")
    return patterns_to_iterate

def contains_source_code(message_text, patterns_to_check):
    for pattern in patterns_to_check:
        if re.search(pattern, message_text):
            return True
    return False