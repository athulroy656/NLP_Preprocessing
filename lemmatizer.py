# lemmatizer.py

from utils import nlp, get_text  # Load spaCy and input text

def lemmatize_text():
    doc = nlp(get_text())  # Apply spaCy's NLP pipeline
    # Return list of "word → lemma" pairs, excluding stopwords and punctuation
    return [f"{token.text} → {token.lemma_}" for token in doc if not token.is_stop and not token.is_punct]

# Run when this file is executed directly
if __name__ == "__main__":
    print("Lemmas:")
    for lemma in lemmatize_text():
        print(lemma)  # Print each lemma
