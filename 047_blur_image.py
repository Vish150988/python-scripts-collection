
from PIL import Image, ImageFilter
import os

def blur_image(image_path, output_path, radius=2):
    \"""Applies a Gaussian blur to an image. Requires 'Pillow'.\"""
    try:
        with Image.open(image_path) as img:
            blurred_img = img.filter(ImageFilter.GaussianBlur(radius))
            blurred_img.save(output_path)
    except IOError as e:
        print(f"Error blurring image: {e}")

if __name__ == "__main__":
    img = Image.new('RGB', (400, 400), color='yellow')
    img.save('blur_test.jpg')
    
    blur_image('blur_test.jpg', 'blurred.jpg', radius=5)
    print("Blurred image.")
    
    os.remove('blur_test.jpg')
    os.remove('blurred.jpg')
