import string
import re
from collections import Counter

def analyze_text(file_path='D:\haggagyat\text analyzer\sample_text.txt'):
    with open(file_path, "r", encoding="utf-8") as f:
        text = f.read()

    # Remove punctuation
    translator = str.maketrans("", "", string.punctuation)
    clean_text = text.translate(translator)

    # Word count
    words = clean_text.lower().split()
    word_count = len(words)

    # Sentence count
    sentences = re.split(r'[.!?]', text)
    sentences = [s for s in sentences if s.strip()]
    sentence_count = len(sentences)

    # Top 10 frequent words
    word_freq = Counter(words)
    top_10_words = word_freq.most_common(10)

    return word_count, sentence_count, top_10_words


if __name__ == "__main__":
    wc, sc, top_words = analyze_text("sample_text.txt")

    print(f"Word Count: {wc}")
    print(f"Sentence Count: {sc}")
    print("Top 10 Most Frequent Words:")
    for word, count in top_words:
        print(f"{word}: {count}")
