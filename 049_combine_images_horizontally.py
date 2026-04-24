
from PIL import Image
import os

def combine_horizontally(image1_path, image2_path, output_path):
    \"""Combines two images horizontally. Requires 'Pillow'.\"""
    try:
        with Image.open(image1_path) as img1, Image.open(image2_path) as img2:
            dst = Image.new('RGB', (img1.width + img2.width, max(img1.height, img2.height)))
            dst.paste(img1, (0, 0))
            dst.paste(img2, (img1.width, 0))
            dst.save(output_path)
    except IOError as e:
        print(f"Error combining images: {e}")

if __name__ == "__main__":
    img1 = Image.new('RGB', (100, 100), color='red')
    img1.save('img1.png')
    img2 = Image.new('RGB', (100, 100), color='blue')
    img2.save('img2.png')

    combine_horizontally('img1.png', 'img2.png', 'combined.png')
    print("Combined two images horizontally.")

    os.remove('img1.png')
    os.remove('img2.png')
    os.remove('combined.png')
