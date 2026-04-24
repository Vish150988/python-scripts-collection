
from urllib.parse import quote, unquote

def url_encode(text):
    \"""URL-encodes a string.\"""
    return quote(text)

def url_decode(encoded_text):
    \"""URL-decodes a string.\"""
    return unquote(encoded_text)

if __name__ == "__main__":
    text = "this is a test with spaces & symbols"
    encoded = url_encode(text)
    decoded = url_decode(encoded)
    print(f"Original: {text}")
    print(f"Encoded: {encoded}")
    print(f"Decoded: {decoded}")
