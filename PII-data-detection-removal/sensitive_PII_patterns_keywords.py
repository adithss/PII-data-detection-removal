
'''
This file is to store RegEx patterns and Keywords.
There are 2 dictionaries and a list.
The dictionary sensitive_patterns stores RegEx patterns.
The list sensitive_keywords stores the keywords.
The dictionary sensitive_keywords_correction stores the sensitive keywords's correction.
'''
import re

sensitive_patterns = {
    "phone": [
        re.compile(r'\d{10}'),  # 1234567890
        re.compile(r'\d{3}[-.\s]??\d{3}[-.\s]??\d{4}'),  # 123-456-7890 or 123.456.7890 or 123 456 7890
        re.compile(r'\(\d{3}\)\s*\d{3}[-.\s]??\d{4}'),  # (123) 456-7890
        re.compile(r'\d{5}[-.\s]??\d{5}')  # 12345-12345 or 12345.12345 or 12345 12345
    ],
    "email": [
    re.compile(r'\b[A-Za-z0-9._%+-]+\@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b')

    ],
    "aadhaar": [
        re.compile(r'[2-9]{1}[0-9]{3}\s[0-9]{4}\s[0-9]{4}'),  # 2xxx xxxx xxxx
        re.compile(r'[2-9]{1}[0-9]{11}'),  # 12-digit Aadhaar number
        re.compile(r'[2-9]{1}[0-9]{3}\s?[0-9]{4}\s?[0-9]{4}'),  # Optional spaces
        re.compile(r'[2-9]{1}\s*[0-9]\s*[0-9]\s*[0-9]\s*[0-9]\s*[0-9]\s*[0-9]\s*[0-9]\s*[0-9]\s*[0-9]\s*[0-9]\s*[0-9]')  # Handle spaces between digits
    ],
    "passport": [
        re.compile(r'[A-PR-WYa-pr-wy][1-9]\d\s?\d{4}[1-9]'),  # Example pattern for passport number
        re.compile(r'[A-Z]{1}[0-9]{7}')  # Indian passport number format
    ],
    "pan": [
        re.compile(r'[A-Z]{5}[0-9]{4}[A-Z]')  # Example pattern for PAN (ABCDE1234F)
    ],
    "credit card": [
        re.compile(r'(?:4[0-9]{12}(?:[0-9]{3})?)'),  # Visa
        re.compile(r'(?:5[1-5][0-9]{14})'),  # MasterCard
        re.compile(r'(?:3[47][0-9]{13})'),  # American Express
        re.compile(r'(?:3(?:0[0-5]|[68][0-9])[0-9]{11})'),  # Diners Club
        re.compile(r'(?:6(?:011|5[0-9]{2})[0-9]{12})'),  # Discover
        re.compile(r'(?:2(?:014|149)[0-9]{11})')  # enRoute
    ],
    "debit card": [
        re.compile(r'(?:4[0-9]{12}(?:[0-9]{3})?)'),  # Visa
        re.compile(r'(?:5[1-5][0-9]{14})'),  # MasterCard
        re.compile(r'(?:3[47][0-9]{13})'),  # American Express
        re.compile(r'(?:3(?:0[0-5]|[68][0-9])[0-9]{11})'),  # Diners Club
        re.compile(r'(?:6(?:011|5[0-9]{2})[0-9]{12})'),  # Discover
        re.compile(r'(?:2(?:014|149)[0-9]{11})')  # enRoute
    ],
    "bank account": [
        re.compile(r'\d{9,18}')  # Generic bank account number pattern (9 to 18 digits)
    ],
    "voter id": [
        re.compile(r'[A-Z]{3}[0-9]{7}')  # Voter ID Number
    ],
    "drivers_license": [
        re.compile(r'[A-Z]{2}\d{2}\s?\d{11}'),  # Example pattern for Indian driver's license
        re.compile(r'[A-Z]{2}-\d{2}-\d{11}')  # With hyphens
    ],
    "ration card": [
        re.compile(r'[A-Z]{2}\d{12}'),  # Ration card format (example pattern)
        re.compile(r'[A-Z]{2}-\d{12}\b')  # With hyphens
    ],
    "epf": [
        re.compile(r'[0-9]{2}-[0-9]{1}-[0-9]{7}'),  # EPF number pattern
        re.compile(r'[0-9]{3}[A-Z]{3}[0-9]{5}[A-Z]{1}')  # UAN format
    ]
}

### Comprehensive Sensitive Keywords

sensitive_keywords = {
    "aadhaar",
    "pan", "permanent account",
    "credit card",
    "debit card",
    "bank account",
    "passport",
    "voter id", "epic",
    "ration card",
    "income tax returns", "itr",
    "employee provident fund", "epf",
    "national population register", "npr",
    "property ownership", "vehicle registration",
    "caste certificate",
    "disability certificate",
    "utility bill",
    "vehicle insurance policy",
    "banking records",
    "financial records",
    "medical records",
    "drivers_license"
}

### Comprehensive Sensitive Keywords Corrections

sensitive_keywords_correction = {
    "password": ["password", "passwrod", "passwrd"],
    "aadhaar": ["aadhar", "adhar", "aadhaar", "adhaar", "adar", "aadar", "adhar card", "aadhar card", "aadhaar card", "adhaar card", "adar card", "aadar card"],
    "credit card": ["credit card", "credt card", "credi card"],
    "debit card": ["debit card", "debt card", "debit crad"],
    "cvv": ["cvv", "cvv code", "cvv number", "cvv no", "cvc", "cvc code"],
    "passport": ["passport", "passprt", "passpot", "pasport"],
    "pan": ["pan", "permanent account number", "permanent account no", "permanent account", "pan card", "pan no", "pan number"],
    "bank account": ["bank account", "bank ac", "bank a/c", "bank acc", "bank account no", "bank account number"],
    "phone": ["phone", "phone number", "phone no", "contact number", "contact no", "mobile number", "mobile no"],
    "email": ["email", "email address", "email id", "email-id", "e-mail"],
    "drivers_license": ["drivers license", "driver license", "dl", "driving license", "driver's license", "driver licence"],
    "voter id": ["voter id", "voter card", "epic", "voter number", "voter card no"]
}