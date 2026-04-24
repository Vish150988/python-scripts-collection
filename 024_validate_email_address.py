
import re

def is_valid_email(email):
    \"""Validates an email address using a regex pattern.\"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

if __name__ == "__main__":
    print(f"test@example.com is valid: {is_valid_email('test@example.com')}")
    print(f"invalid-email is valid: {is_valid_email('invalid-email')}")
