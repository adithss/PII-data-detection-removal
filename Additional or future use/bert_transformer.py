# transformers_integration.py
from transformers import AutoTokenizer, AutoModelForTokenClassification, pipeline

# Load the tokenizer and model
tokenizer = AutoTokenizer.from_pretrained("dbmdz/bert-large-cased-finetuned-conll03-english")
model = AutoModelForTokenClassification.from_pretrained("dbmdz/bert-large-cased-finetuned-conll03-english")

# Create a pipeline for NER
ner_pipeline = pipeline("ner", model=model, tokenizer=tokenizer)

# transformers_integration.py continued
def detect_pii_with_bert(text):
    ner_results = ner_pipeline(text)
    detected_pii = []

    for entity in ner_results:
        if entity['entity_group'] in ['PER', 'ORG', 'LOC', 'MISC', 'EMAIL']:  # Customize based on your PII needs
            detected_pii.append(entity['word'])
    
    return detected_pii

# Create a pipeline for NER
ner_pipeline = pipeline("ner", model=model, tokenizer=tokenizer)

# Test the pipeline
text = "John's credit card number is 1234 5678 9101 1121 and his email is john.doe@example.com"
ner_results = ner_pipeline(text)
print(detect_pii_with_bert(text))


