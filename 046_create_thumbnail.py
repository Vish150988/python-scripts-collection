
from PIL import Image
import os

def create_thumbnail(image_path, output_path, size=(128, 128)):
    \"""Creates a thumbnail for an image. Requires 'Pillow'.\"""
    try:
        with Image.open(image_path) as img:
            img.thumbnail(size)
            img.save(output_path)
    except IOError as e:
        print(f"Error creating thumbnail: {e}")

if __name__ == "__main__":
    img = Image.new('RGB', (800, 600), color='cyan')
    img.save('thumb_test.jpg')
    
    create_thumbnail('thumb_test.jpg', 'thumb_result.jpg')
    print("Created thumbnail for image.")
    
    os.remove('thumb_test.jpg')
    os.remove('thumb_result.jpg')
