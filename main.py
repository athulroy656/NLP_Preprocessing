# main.py

from tokenizer import tokenize_text
from lemmatizer import lemmatize_text
from stemmer import stem_text

# Run all processing steps in one file
print("\n🔹 Tokenization (without stopwords):")
print(tokenize_text())

print("\n🔹 Lemmatization (without stopwords):")
for lemma in lemmatize_text():
    print(lemma)

print("\n🔹 Stemming (NLTK PorterStemmer, no stopwords):")
for stem in stem_text():
    print(stem)
