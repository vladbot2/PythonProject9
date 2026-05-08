import string

import nltk
from nltk.tokenize import word_tokenize

nltk.download("punkt", quiet=True)
nltk.download("punkt_tab", quiet=True)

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

print("Загальна кількість токенів:", len(tokens))
print("Перші 10 токенів:", tokens[:10])
