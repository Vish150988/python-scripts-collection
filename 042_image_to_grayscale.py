
from PIL import Image
import os

def convert_to_grayscale(image_path, output_path):
    \"""Converts an image to grayscale. Requires 'Pillow'.\"""
    try:
        with Image.open(image_path) as img:
            grayscale_img = img.convert('L')
            grayscale_img.save(output_path)
    except IOError as e:
        print(f"Error converting image: {e}")

if __name__ == "__main__":
    img = Image.new('RGB', (100, 100), color = 'blue')
    img.save('test_color.png')
    
    convert_to_grayscale('test_color.png', 'test_gray.png')
    print("Converted test_color.png to grayscale.")
    
    os.remove('test_color.png')
    os.remove('test_gray.png')
