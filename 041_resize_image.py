
from PIL import Image
import os

def resize_image(image_path, output_path, size=(128, 128)):
    \"""Resizes an image to a given size. Requires 'Pillow'.\"""
    try:
        with Image.open(image_path) as img:
            img.thumbnail(size)
            img.save(output_path)
    except IOError as e:
        print(f"Error resizing image: {e}")

if __name__ == "__main__":
    # Create a dummy image
    img = Image.new('RGB', (500, 500), color = 'red')
    img.save('test_img.png')
    
    resize_image('test_img.png', 'resized.png')
    print("Resized test_img.png to resized.png")
    
    # Cleanup
    os.remove('test_img.png')
    os.remove('resized.png')
