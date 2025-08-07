from redact import redact
from preprocess import preprocess_text
from nlp_copy import tag_message, sensitive_PII_data,tag_data,tag_message

def contains_pii(text):
    return tag_message(text)
# Sample text message
#text_message = "Hey I'll send you my aadhar card here is the number: 1302 2353 1876 do look into it and my gender is female"

# Process the message
aadhaar_card_test_examples = [
    # With Aadhaar number and Aadhaar word (with spelling mistakes)
    "I need to update my Aadher card with my new adhaar number: 1234 5678 9101.",
    "The deadline for linking PAN with adhar card is approaching. Please provide your adhaar number:9876 5432 1098.",
    "My adhaar card number is 9876 5432 1098, but unfortunately, I lost my physical aadhar card.",
    
    # With Aadhaar word and no number (with spelling mistakes)
    "Have you applied for your adhaar card yet?",
    "My adhar card details need to be updated.",
    "Is it necessary to carry the adhaar card for this procedure?",
    
    # With Aadhaar number and no Aadhaar word (with spelling mistakes)
    "Please verify my number: 4567 8901 2345.",
    "I forgot my number, can you help me retrieve it? It's 982893849384.",
    "The bank requires my number for KYC purposes. It's 4567 8901 2345. Friend no is 9843 2323 4232",
    
    # Without Aadhaar number with Aadhar word (with spelling mistakes)
    "I lost my adhar card, need to apply for a duplicate.",
    "The government has made adhar card mandatory for various services.",
    "Do I need to carry my adhaar card for the verification process?",
    '8384, 4343 4343 is my no,'
]

tag=['With Aadhaar number and Aadhaar word',
     'With Aadhaar word and no number',
     'With Aadhaar number and no Aadhaar word',
     'Without Aadhaar number and with Aadhaar word',    
]

email_test_examples = [
    'My email is abc123@gmail.com',
    'hi my mail is deep123@gmail.com',
    'sus@gmail.com',
]

password_test_examples = [
    'AB1234567 is my Passport'
]

passport_test_examples = [
    'My passport is A90 83748'
]

phone_test_examples = [ ' hi this is my phone no 123-456-7890',
                        '123.456.7890',
                        '+91-9876543210',   
                        '011-23456789',
                        '12 3456-7890 ','invalid +91-123456789'        
                    ]

pancard_test_examples = [ 'hey!, this is my pan number 23ZAABN18J',
                            'my pan card number is BNZAA2318J ','ABCDE12345G','ABCDEF1234']


credit_debit_test_examples = [ 'visa-valid 4123456789012 ','visa-invalid 5123456789012345',
                              'mastercard-valid 5312345678901234','mastercard-invalid 561234567890123 '
]

voter_test_example = [ "ABC-1234567","AB/12/345/678901"] #"ABC1234567", "ABC 1234567","AB12345678901","AB 12 345 678901"

driverlicense_test_example = ['DL123456789012','DL-12-34567890123','DL-123-4567890123 ']

ration_test_example =[' TN123456789012','DL123456789012']

epf_test_example =['456ABC12345B ','123ABCD12345D','DEF7654321D'] # is this epf TN/MAS/654321/000/1234567



my_test = "1234567819273 is the number for my +91-9876543210"


#for my_test in my_test:

print(preprocess_text(my_test))

print("Tag Data\n")

    
print(tag_data(my_test))

print("tag message\n")
print(tag_message(my_test))
print("redacted\n")
print(redact(my_test))
print('\n')

print("*********")

