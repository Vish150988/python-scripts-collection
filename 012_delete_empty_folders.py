
import os

def delete_empty_folders(root_dir):
    \"""Deletes all empty subfolders within a directory.\"""
    deleted_folders = []
    for dirpath, dirnames, filenames in os.walk(root_dir, topdown=False):
        if not dirnames and not filenames:
            try:
                os.rmdir(dirpath)
                deleted_folders.append(dirpath)
            except OSError as e:
                print(f"Error deleting {dirpath}: {e}")
    return deleted_folders

if __name__ == "__main__":
    # Create test directories
    if not os.path.exists('test_empty/sub'): os.makedirs('test_empty/sub')
    open('test_empty/file.txt', 'w').close()
    
    print(f"Deleted folders: {delete_empty_folders('test_empty')}")
    
    # Cleanup
    os.remove('test_empty/file.txt')
    os.rmdir('test_empty')
