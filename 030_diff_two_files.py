
import difflib

def diff_files(file1_path, file2_path):
    \"""Compares two text files and returns the differences.\"""
    with open(file1_path) as f1, open(file2_path) as f2:
        file1_lines = f1.readlines()
        file2_lines = f2.readlines()
    
    diff = difflib.unified_diff(file1_lines, file2_lines, fromfile=file1_path, tofile=file2_path, lineterm='')
    return list(diff)

if __name__ == "__main__":
    with open('file1.txt', 'w') as f: f.write('hello\nworld')
    with open('file2.txt', 'w') as f: f.write('hello\npython')
    
    differences = diff_files('file1.txt', 'file2.txt')
    print('\n'.join(differences))
    
    # Cleanup
    os.remove('file1.txt')
    os.remove('file2.txt')
