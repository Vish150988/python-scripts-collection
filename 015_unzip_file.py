
import os
import shutil

def unzip_file(zip_path, extract_to_dir):
    \"""Unzips a zip file to a specified directory.\"""
    shutil.unpack_archive(zip_path, extract_to_dir)

if __name__ == "__main__":
    if not os.path.exists('unzip_test'): os.mkdir('unzip_test')
    if not os.path.exists('zip_test_folder_2'): os.mkdir('zip_test_folder_2')
    open('zip_test_folder_2/test.txt', 'w').close()
    shutil.make_archive('test_zip', 'zip', 'zip_test_folder_2')
    
    unzip_file('test_zip.zip', 'unzip_test')
    print("Unzipped to 'unzip_test'")
    print(os.listdir('unzip_test'))
    
    # Cleanup
    shutil.rmtree('unzip_test')
    shutil.rmtree('zip_test_folder_2')
    os.remove('test_zip.zip')
