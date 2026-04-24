
import os

def bulk_rename(directory, prefix="file_"):
    \"""Renames all files in a directory with a given prefix.\"""
    for i, filename in enumerate(os.listdir(directory)):
        if os.path.isfile(os.path.join(directory, filename)):
            new_name = f"{prefix}{i+1}{os.path.splitext(filename)[1]}"
            os.rename(os.path.join(directory, filename), os.path.join(directory, new_name))

if __name__ == "__main__":
    if not os.path.exists('bulk_rename_test'): os.mkdir('bulk_rename_test')
    open('bulk_rename_test/a.txt', 'w').close()
    open('bulk_rename_test/b.txt', 'w').close()
    
    bulk_rename('bulk_rename_test', 'renamed_')
    print(f"Files in 'bulk_rename_test': {os.listdir('bulk_rename_test')}")
    
    # Cleanup
    for f in os.listdir('bulk_rename_test'): os.remove(os.path.join('bulk_rename_test', f))
    os.rmdir('bulk_rename_test')
