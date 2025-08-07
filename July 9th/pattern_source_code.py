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
    patterns=select_languages(selected_languages)
    for pattern in patterns:
        if re.search(pattern, message_text):
            return True
    return False
