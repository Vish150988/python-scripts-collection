
from PIL import Image
import os

def get_dominant_color(image_path, num_colors=1):
    \"""Finds the dominant color(s) in an image. Requires 'Pillow'.\"""
    try:
        with Image.open(image_path) as img:
            img = img.convert('RGB')
            # Resize for speed
            img.thumbnail((100, 100))
            # Get colors
            colors = img.getcolors(img.size[0] * img.size[1])
            # Sort by count
            sorted_colors = sorted(colors, key=lambda t: t[0], reverse=True)
            return [color[1] for color in sorted_colors[:num_colors]]
    except (IOError, TypeError) as e:
        print(f"Error getting dominant color: {e}")
        return []

if __name__ == "__main__":
    img = Image.new('RGB', (100, 100), color='navy')
    draw = ImageDraw.Draw(img)
    draw.rectangle([25, 25, 75, 75], fill='red')
    img.save('dominant_test.png')

    print(f"Dominant colors: {get_dominant_color('dominant_test.png', 2)}")

    os.remove('dominant_test.png')
