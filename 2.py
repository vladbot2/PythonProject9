import string

import nltk
from nltk.stem import PorterStemmer, WordNetLemmatizer
from nltk.tokenize import word_tokenize

nltk.download("punkt", quiet=True)
nltk.download("punkt_tab", quiet=True)
nltk.download("wordnet", quiet=True)

reviews = [
    "The product is excellent and very easy to use.",
    "I love the fast delivery and friendly support.",
    "The battery life is poor and the screen is dim.",
    "This app works smoothly and saves a lot of time.",
    "The package arrived late and the box was damaged.",
    "Customer service was helpful and solved my problem quickly.",
]

text = " ".join(reviews)
clean_text = text.lower().translate(str.maketrans("", "", string.punctuation))
tokens = word_tokenize(clean_text)

lemmatizer = WordNetLemmatizer()
stemmer = PorterStemmer()

print(f"{'Початкове слово':<20}{'Лемма':<20}{'Стем':<20}")
for token in tokens[:10]:
    print(f"{token:<20}{lemmatizer.lemmatize(token):<20}{stemmer.stem(token):<20}")
