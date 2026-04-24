
import random
import string

def generate_password(length=12, include_digits=True, include_symbols=True):
    \"""Generates a random password.\"""
    chars = string.ascii_letters
    if include_digits: chars += string.digits
    if include_symbols: chars += string.punctuation
    if not chars: raise ValueError("Cannot generate password without any character types selected.")
    return ''.join(random.choice(chars) for _ in range(length))

if __name__ == "__main__":
    print(f"Random password: {generate_password()}")
