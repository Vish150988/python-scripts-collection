
import random
import string

def generate_password(length=12, include_digits=True, include_symbols=True):
    \"""Generates a random password with specified length and character types.\"""
    chars = string.ascii_letters
    if include_digits:
        chars += string.digits
    if include_symbols:
        chars += string.punctuation

    if not chars:
        raise ValueError("Cannot generate password without any character types selected.")

    password = ''.join(random.choice(chars) for _ in range(length))
    return password

if __name__ == "__main__":
    print(f"Random password (12 chars): {generate_password()}")
    print(f"Random password (16 chars, no symbols): {generate_password(length=16, include_symbols=False)}")
    print(f"Random password (8 chars, digits only): {generate_password(length=8, include_symbols=False, include_digits=True)}")
