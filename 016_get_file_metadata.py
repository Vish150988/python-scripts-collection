
import os
import datetime

def get_file_metadata(file_path):
    \"""Gets metadata for a given file.\"""
    stats = os.stat(file_path)
    return {
        'size_bytes': stats.st_size,
        'created_at': datetime.datetime.fromtimestamp(stats.st_ctime),
        'modified_at': datetime.datetime.fromtimestamp(stats.st_mtime)
    }

if __name__ == "__main__":
    open('meta_test.txt', 'w').close()
    print(f"Metadata for meta_test.txt: {get_file_metadata('meta_test.txt')}")
    os.remove('meta_test.txt')
