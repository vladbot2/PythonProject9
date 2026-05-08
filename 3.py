import string
from collections import Counter

import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

nltk.download("punkt", quiet=True)
nltk.download("punkt_tab", quiet=True)
nltk.download("stopwords", quiet=True)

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

stop_words = set(stopwords.words("english"))
filtered_tokens = [token for token in tokens if token not in stop_words]
word_frequency = Counter(filtered_tokens)

for word, frequency in word_frequency.most_common(10):
    print(word, frequency)
