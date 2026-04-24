
import base64

def encode_string(data_string):
    \"""Base64 encodes a string.\"""
    return base64.b64encode(data_string.encode('utf-8')).decode('utf-8')

def decode_string(encoded_string):
    \"""Base64 decodes a string.\"""
    return base64.b64decode(encoded_string.encode('utf-8')).decode('utf-8')

if __name__ == "__main__":
    original = "Hello Python!"
    encoded = encode_string(original)
    decoded = decode_string(encoded)
    print(f"Original: {original}")
    print(f"Encoded: {encoded}")
    print(f"Decoded: {decoded}")
