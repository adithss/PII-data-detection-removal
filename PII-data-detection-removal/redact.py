'''
File provides function redact.
    redact() works as follows:
        Redacts sensiive messages present in messages.

        Replaces the sensitive message using a string made up of Xs for the length of the
        sensitive information.
'''

from nlp import tag_data
import re

def redact(message):
    '''
    Redacts sensitive messages present in messages.

    Replaces the sensitive message using a string made up of Xs for the length of the
    sensitive information.
    '''
    sensitive_data = tag_data(message)
    redacted_message = message  # Initialize with original message
    for label, data_list in sensitive_data.items():
        for sensitive_data in data_list:
            redacted_message = re.sub(r'\b' + re.escape(sensitive_data) + r'\b', 'X' * len(sensitive_data), redacted_message)
            
    return redacted_message
