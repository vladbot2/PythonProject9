import csv
import random
import string
from collections import Counter

import nltk
from nltk.corpus import movie_reviews, stopwords

nltk.download("movie_reviews", quiet=True)
nltk.download("stopwords", quiet=True)

stop_words = set(stopwords.words("english"))
punctuation = set(string.punctuation)

random_reviews = random.sample(movie_reviews.fileids(), 5)

for file_id in random_reviews:
    tokens = movie_reviews.words(file_id)
    print(file_id, list(tokens[:20]))

results = []

for category in movie_reviews.categories():
    words = [
        word.lower()
        for file_id in movie_reviews.fileids(category)
        for word in movie_reviews.words(file_id)
        if word.lower() not in stop_words and word not in punctuation
    ]

    word_frequency = Counter(words)

    for word, frequency in word_frequency.most_common(10):
        results.append([category, word, frequency])

with open("review_tokens.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Категорія", "Слово", "Частота"])
    writer.writerows(results)
