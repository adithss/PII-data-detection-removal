import re
from sensitive_PII_patterns_keywords import sensitive_patterns

# Function to generate training examples
def generate_training_examples(patterns):
    training_data = []
    for pattern, label in patterns.items():
        matches = re.finditer(pattern, sample_text)  # sample_text should be a representative text snippet
        for match in matches:
            start, end = match.span()
            tokens = sample_text.split()[start:end]
            labeled_tokens = [(token, label) if i == 0 else (token, 'I-' + label) for i, token in enumerate(tokens)]
            training_data.append(labeled_tokens)
    return training_data

# Sample text
sample_text = "John Doe's email is john.doe@example.com"

# Generate training examples
training_examples = generate_training_examples(sensitive_patterns)

# Save training examples to a file
with open('training_data.txt', 'w') as f:
    for example in training_examples:
        for token, label in example:
            f.write(f"{token}\t{label}\n")
        f.write('\n')
