
import re

def count_words(text):
    \"""Counts the number of words in a given text string.\"""
    words = re.findall(r'\b\w+\b', text.lower())
    return len(words)

if __name__ == "__main__":
    print(f"Word count: {count_words('This is a sample sentence.')}")
