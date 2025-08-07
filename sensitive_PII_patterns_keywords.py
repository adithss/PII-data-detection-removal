
'''
This file is to store RegEx patterns and Keywords.
There are 2 dictionaries and a list.
The dictionary sensitive_patterns stores RegEx patterns.
The list sensitive_keywords stores the keywords.
The dictionary sensitive_keywords_correction stores the sensitive keywords's correction.
'''
import re

sensitive_patterns = {
    "aadhaar": [
        re.compile(r'\b[2-9]{1}[0-9]{3}\s[0-9]{4}\s[0-9]{4}\b'),  # 2xxx xxxx xxxx
        re.compile(r'\b[2-9]{1}[0-9]{11}\b'),  # 12-digit Aadhaar number
        re.compile(r'\b[2-9]{1}[0-9]{3}\s?[0-9]{4}\s?[0-9]{4}\b'),  # Optional spaces
        re.compile(r'\b[2-9]{1}\s*[0-9]\s*[0-9]\s*[0-9]\s*[0-9]\s*[0-9]\s*[0-9]\s*[0-9]\s*[0-9]\s*[0-9]\s*[0-9]\s*[0-9]\b')  # Handle spaces between digits remove as phone numbers are also being detected
    ],
    "phone": [
        re.compile(r'\b\d{10}\b'),  # 1234567890
        re.compile(r'\b\d{3}[-.\s]??\d{3}[-.\s]??\d{4}\b'),  # 123-456-7890 or 123.456.7890 or 123 456 7890
        re.compile(r'\b\(\d{3}\)\s*\d{3}[-.\s]??\d{4}\b'),  # (123) 456-7890
        re.compile(r'\b\d{5}[-.\s]??\d{5}\b')  # 12345-12345 or 12345.12345 or 12345 12345
    ],
    "email": [
        re.compile(r'\b[A-Za-z0-9._%+-]+\@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b')
    ],
    "passport": [
        re.compile(r'\b[A-PR-WYa-pr-wy][1-9]\d\s?\d{4}[1-9]\b'),  # Example pattern for passport number
        re.compile(r'\b[A-Za-z]{1}[1-9]{1}[0-9]{1}\s?[0-9]{4}[1-9]{1}\b'),  # Indian passport number format
    ],
    "pan": [
        re.compile(r'\b[A-Z]{5}[0-9]{4}[A-Z]\b')  # Example pattern for PAN (ABCDE1234F)
    ],
    "credit_debit": [
        re.compile(r'\b(?:4[0-9]{12}(?:[0-9]{3})?)\b'),  # Visa
        re.compile(r'\b^(?:5[1-5][0-9]{2}|222[1-9]|22[3-9][0-9]|2[3-6][0-9]{2}|27[01][0-9]|2720)[0-9]{12}$\b'),  # MasterCard
        re.compile(r'\b(?:3[47][0-9]{13})\b'),  # American Express
        re.compile(r'\b(?:3(?:0[0-5]|[68][0-9])[0-9]{11})\b'),  # Diners Club
        re.compile(r'\b(?:6(?:011|5[0-9]{2})[0-9]{12})\b'),  # Discover
        re.compile(r'\b(?:2(?:014|149)[0-9]{11})\b')  # enRoute
    ],
    "bank account": [
        re.compile(r'\b\d{9,18}\b')  # Generic bank account number pattern (9 to 18 digits)
    ],
    "voter id" : [
        re.compile(r'\b[A-Z]{3}\d{7}\b'),  # New Voter ID Number: ABC1234567
        re.compile(r'\b[A-Z]{3}\s*\d{7}\b'),  # New Voter ID with spaces: ABC 1234567
        re.compile(r'\b[A-Z]{3}-?\d{7}\b'),  # New Voter ID with optional hyphens: ABC-1234567
        re.compile(r'\b[A-Z]{2}\s?\d{2}\s?\d{3}\s?\d{6}\b'),  # Old Voter ID without slashes: AB 12 345 678901
        re.compile(r'\b[A-Z]{2}/\d{2}/\d{3}/\d{6}\b') , # Old Voter ID with slashes: AB/12/345/678901
    ],
   "driver_license": [
    re.compile(r'\b[A-Z]{2}\d{2}\s?\d{11}\b'),  # Example pattern for Indian driver's license
    re.compile(r'\b[A-Z]{2}-\d{2}-\d{11}\b'),  # With hyphens
    re.compile(r'\b[A-Z]{2}\d{13}\b'),  # Without space or hyphens
    ],
   "ration_card" : [
    re.compile(r'\b[A-Z]{2}\d{12}\b'),  # Ration card format (example pattern)
    re.compile(r'\b[A-Z]{2}-\d{12}\b'),  # With hyphens
    re.compile(r'\b[A-Z]{1,2}\d{2,12}\b'),  # More generalized format
    re.compile(r'\b\d{10}\b'),  # Ration card number without any alphabetic prefix
    re.compile(r'\b[A-Z]{2}\d{10}\b')  # Ration card with two-letter state code followed by ten digits
    # Add more patterns as needed for specific variations or additional formats
    ],
    "epf": [
        re.compile(r'\b\d{2}-\d{1}-\d{7}\b'),  # EPF number pattern
        re.compile(r'\b\d{3}[A-Z]{3}\d{5}[A-Z]{1}\b'),  # UAN format
        re.compile(r'\b[A-Z]{3}\d{7}[A-Z]{1}\b'),  # Another possible format
        re.compile(r'\b\d{3}[A-Z]{4}\d{5}[A-Z]{1}\b'),  # Additional UAN format
        re.compile(r'\b\d{3}[A-Z]{3}\d{5}[A-Z]{2}\b'),  # Additional UAN format
        re.compile(r'\b\d{3}[A-Z]{3}\d{5}\b')  # UAN format without a suffix
    ],
    "pin": [
        re.compile(r'\b\d{4}\b')
    ],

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
    "drivers_license",
    "pin"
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