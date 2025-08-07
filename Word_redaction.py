from docx import Document
from redact import redact
from word_extract import extract_text_from_word

def redact_word(doc, output_path):
    for paragraph in doc.paragraphs:
        redacted_text = redact(paragraph.text)
        paragraph.clear()
        paragraph.add_run(redacted_text)

    # Redact the tables
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                redacted_text = redact(cell.text)
                cell.text = redacted_text
    
    # Save the redacted document
    doc.save(output_path)

# Example usage
if __name__ == "__main__":
    # Paths to input and output Word documents
    input_word_path = '../AADHAR TEST.docx'
    
    with open(input_word_path, 'rb') as file:
        doc = Document(file)  # Load the Word document

    redacted_word_path = '../output_redacted.docx'

    # Redact the sensitive data
    redact_word(doc, redacted_word_path)
