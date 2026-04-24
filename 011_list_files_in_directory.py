
import os

def list_files(directory_path, extension=None):
    \"""Lists files in a directory, optionally filtered by extension.\"""
    try:
        files = [f for f in os.listdir(directory_path) if os.path.isfile(os.path.join(directory_path, f))]
        if extension:
            return [f for f in files if f.endswith(extension)]
        return files
    except FileNotFoundError:
        return []

if __name__ == "__main__":
    print(f"Files in current directory: {list_files('.')[:5]}")
