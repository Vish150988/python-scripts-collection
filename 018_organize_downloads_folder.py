
import os
import shutil

def organize_folder(folder_path):
    \"""Organizes files in a folder into subdirectories by file type.\"""
    for filename in os.listdir(folder_path):
        if os.path.isfile(os.path.join(folder_path, filename)):
            extension = filename.split('.')[-1].lower()
            if extension:
                dest_dir = os.path.join(folder_path, extension)
                if not os.path.exists(dest_dir):
                    os.makedirs(dest_dir)
                shutil.move(os.path.join(folder_path, filename), os.path.join(dest_dir, filename))

if __name__ == "__main__":
    if not os.path.exists('organize_test'): os.mkdir('organize_test')
    open('organize_test/doc.pdf', 'w').close()
    open('organize_test/image.jpg', 'w').close()
    
    organize_folder('organize_test')
    print(f"Contents of organize_test: {os.listdir('organize_test')}")
    
    # Cleanup
    shutil.rmtree('organize_test')
