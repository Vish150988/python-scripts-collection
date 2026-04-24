
import os
import shutil

def zip_folder(folder_path, output_path):
    \"""Zips an entire folder.\"""
    shutil.make_archive(output_path, 'zip', folder_path)

if __name__ == "__main__":
    if not os.path.exists('zip_test_folder'): os.mkdir('zip_test_folder')
    open('zip_test_folder/test.txt', 'w').close()
    
    zip_folder('zip_test_folder', 'zipped_folder')
    print("Created zipped_folder.zip")
    
    # Cleanup
    os.remove('zip_test_folder/test.txt')
    os.rmdir('zip_test_folder')
    os.remove('zipped_folder.zip')
