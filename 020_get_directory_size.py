
import os

def get_dir_size(start_path='.'):
    \"""Calculates the total size of a directory.\"""
    total_size = 0
    for dirpath, _, filenames in os.walk(start_path):
        for f in filenames:
            fp = os.path.join(dirpath, f)
            if not os.path.islink(fp):
                total_size += os.path.getsize(fp)
    return total_size

if __name__ == "__main__":
    size_in_bytes = get_dir_size('.')
    size_in_mb = size_in_bytes / (1024 * 1024)
    print(f"Size of current directory: {size_in_mb:.2f} MB")
