
from PIL import Image
import os

def rotate_image(image_path, output_path, angle=90):
    \"""Rotates an image by a given angle. Requires 'Pillow'.\"""
    try:
        with Image.open(image_path) as img:
            rotated_img = img.rotate(angle, expand=True)
            rotated_img.save(output_path)
    except IOError as e:
        print(f"Error rotating image: {e}")

if __name__ == "__main__":
    img = Image.new('RGB', (200, 100), color = 'green')
    img.save('test_rect.png')
    
    rotate_image('test_rect.png', 'rotated.png', 45)
    print("Rotated test_rect.png by 45 degrees.")
    
    os.remove('test_rect.png')
    os.remove('rotated.png')
