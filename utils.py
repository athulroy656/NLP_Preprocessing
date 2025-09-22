# utils.py

# Import spaCy and nltk libraries
import spacy
import nltk

# Download the punkt tokenizer from NLTK (used internally by stemmer or others)
nltk.download('punkt')

# Load the English NLP model from spaCy
nlp = spacy.load("en_core_web_sm")

# Function to read text from a file
def get_text(filename="input_text.txt"):
    # Open file and read the content
    with open(filename, "r", encoding="utf-8") as file:
        return file.read()
