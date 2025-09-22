# tokenizer.py

from utils import nlp, get_text  # Import spaCy model and text loader from utils.py

def tokenize_text():
    doc = nlp(get_text())  # Process the input text using spaCy pipeline
    # Return list of tokens excluding stopwords and punctuation
    return [token.text for token in doc if not token.is_stop and not token.is_punct]

# Run when this file is executed directly
if __name__ == "__main__":
    print("Tokens:")
    print(tokenize_text())  # Print tokens
