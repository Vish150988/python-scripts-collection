
from PIL import Image
import os

def convert_image_format(image_path, output_path, new_format='JPEG'):
    \"""Converts an image to a new format. Requires 'Pillow'.\"""
    try:
        with Image.open(image_path) as img:
            # When saving to JPEG, ensure the image doesn't have an alpha channel
            if new_format.upper() == 'JPEG' and img.mode in ("RGBA", "P"):
                img = img.convert("RGB")
            img.save(output_path, new_format)
    except IOError as e:
        print(f"Error converting image: {e}")

if __name__ == "__main__":
    img = Image.new('RGBA', (100, 100), color=(255,0,0,128))
    img.save('convert_test.png')
    
    convert_image_format('convert_test.png', 'converted.jpg', 'JPEG')
    print("Converted PNG to JPG.")
    
    os.remove('convert_test.png')
    os.remove('converted.jpg')
