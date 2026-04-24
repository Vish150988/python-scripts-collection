
import re

def count_words(text):
    \"""Counts the number of words in a given text string.
    Words are defined as sequences of alphanumeric characters.
    \"""
    words = re.findall(r'\b\w+\b', text.lower())
    return len(words)

if __name__ == "__main__":
    sample_text = "This is a sample text. It has several words, and punctuation."
    word_count = count_words(sample_text)
    print(f"Text: '{sample_text}'")
    print(f"Word count: {word_count}")

    another_text = "Hello world! How are you doing today?"
    word_count = count_words(another_text)
    print(f"Text: '{another_text}'")
    print(f"Word count: {word_count}")
