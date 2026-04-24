
import hashlib

def generate_checksum(file_path, algorithm='sha256'):
    \"""Generates a checksum for a file.\"""
    hash_func = hashlib.new(algorithm)
    with open(file_path, 'rb') as f:
        for chunk in iter(lambda: f.read(4096), b""):
            hash_func.update(chunk)
    return hash_func.hexdigest()

if __name__ == "__main__":
    with open('checksum_test.txt', 'w') as f: f.write('hello world')
    
    print(f"SHA256 checksum: {generate_checksum('checksum_test.txt')}")
    
    # Cleanup
    os.remove('checksum_test.txt')
