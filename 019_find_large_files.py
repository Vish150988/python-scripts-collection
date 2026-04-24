
import os

def find_large_files(folder_path, min_size_mb):
    \"""Finds files larger than a specified size in MB.\"""
    large_files = []
    for dirpath, _, filenames in os.walk(folder_path):
        for filename in filenames:
            file_path = os.path.join(dirpath, filename)
            if os.path.getsize(file_path) > min_size_mb * 1024 * 1024:
                large_files.append(file_path)
    return large_files

if __name__ == "__main__":
    # Be careful running this on large directories!
    # print(f"Large files (>10MB) in current directory: {find_large_files('.', 10)}")
    print("This script can be used to find large files, e.g., find_large_files('/path/to/search', 100) for files >100MB.")
