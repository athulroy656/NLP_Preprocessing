# stemmer.py

from utils import nlp, get_text  # Load NLP tools and text
from nltk.stem import PorterStemmer  # Import Porter Stemmer

stemmer = PorterStemmer()  # Initialize the stemmer

def stem_text():
    doc = nlp(get_text())  # Parse input text
    # Apply stemming only to words (skip punctuation and stopwords)
    return [f"{token.text} → {stemmer.stem(token.text)}"
            for token in doc if token.is_alpha and not token.is_stop]

# Run when this file is executed directly
if __name__ == "__main__":
    print("Stems:")
    for stem in stem_text():
        print(stem)  # Print stemmed output
