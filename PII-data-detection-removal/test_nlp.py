from redact import redact
from preprocess import preprocess_text
from nlp import tag_message
import nlp

def contains_pii(text):
    return nlp.tag_message(text)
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
    "I forgot my number, can you help me retrieve it? It's 45678901 2345.",
    "The bank requires my number for KYC purposes. It's 4567 8901 2345.",
    
    # Without Aadhaar number with Aadhar word (with spelling mistakes)
    "I lost my adhar card, need to apply for a duplicate.",
    "The government has made adhar card mandatory for various services.",
    "Do I need to carry my adhaar card for the verification process?",
]

tag=['With Aadhaar number and Aadhaar word',
     'With Aadhaar word and no number',
     'With Aadhaar number and no Aadhaar word',
     'Without Aadhaar number and with Aadhaar word',    
]

email_test_examples = [
    'My email is abc123$gmail.com',
    'hi my mail is deep123@gmail.com',
    'sus@gmail.com'
]

password_test_examples = [
    'AB1234567'
]

count=0
i=0

for test in password_test_examples:
    # if count%3==0:
    #     print('\n',tag[i],'\n')
    #     i=i+1
    print(preprocess_text(test))
    print("Message Redaction:", redact(test))
    print(contains_pii(test))
    
    if tag_message(test):
        print('sensitive')
    else:
        print('not sensitive')
    
    count+=1
    
print('\n')


