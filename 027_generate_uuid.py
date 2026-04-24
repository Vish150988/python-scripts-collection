
import uuid

def generate_uuid():
    \"""Generates a unique UUID (version 4).\"""
    return str(uuid.uuid4())

if __name__ == "__main__":
    print(f"Generated UUID: {generate_uuid()}")
