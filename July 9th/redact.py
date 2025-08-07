'''
File provides function redact.
    redact() works as follows:
        Redacts sensiive messages present in messages.

        Replaces the sensitive message using a string made up of Xs for the length of the
        sensitive information.
'''

from nlp import sensitive_PII_data
import re

def redact(message):
    '''
    Redacts sensitive messages present in messages.

    Replaces the sensitive message using a string made up of Xs for the length of the
    sensitive information.
    '''
    sensitive_data = sensitive_PII_data(message)
    sorted_sensitive_data = sorted(sensitive_data, key=len, reverse=True)
    redacted_message = message  # Initialize with original message
    
   # Define regex pattern for voter ID with slashes
    pattern_slashes = re.compile(r'\b[A-Z]{2}/[0-9]{2}/[0-9]{3}/[0-9]{6}\b')

    # Define regex pattern for voter ID without slashes
    pattern_no_slashes = re.compile(r'\b[A-Z]{2}\s?[0-9]{2}\s?[0-9]{3}\s?[0-9]{6}\b')

    # Define regex pattern for voter ID in format ABC-1234567
    pattern_ABC = re.compile(r'\b[A-Z]{3}-?[0-9]{7}\b')

    # Redact voter IDs with slashes
    redacted_message = pattern_slashes.sub(lambda x: 'X' * len(x.group()), message)

    # Redact voter IDs without slashes
    redacted_message = pattern_no_slashes.sub(lambda x: 'X' * len(x.group()), redacted_message)

    # Redact voter IDs in format ABC-1234567
    redacted_message = pattern_ABC.sub(lambda x: 'X' * len(x.group()), redacted_message)

    for PII in sorted_sensitive_data:
        redacted_message = re.sub(PII, 'X' * len(PII), redacted_message)
            
    return redacted_message

