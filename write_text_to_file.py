
import os

def write_to_file(file_path, text_content, mode='w'):
    \"""Writes text content to a specified file.
    Mode 'w' for overwrite, 'a' for append.
    \"""
    try:
        with open(file_path, mode) as f:
            f.write(text_content)
        print(f"Successfully wrote to {file_path} in mode '{mode}'.")
    except Exception as e:
        print(f"Error writing to file: {e}")

if __name__ == "__main__":
    # Example usage:
    test_file = "output.txt"
    write_to_file(test_file, "Hello, this is a test.\n")
    write_to_file(test_file, "This line is appended.\n", mode='a')
    with open(test_file, "r") as f:
        print("Content of output.txt:\n", f.read())
    # Clean up
    if os.path.exists(test_file):
        os.remove(test_file)
