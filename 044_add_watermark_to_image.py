
from PIL import Image, ImageDraw, ImageFont
import os

def add_watermark(image_path, output_path, text="Copyright", position=(10,10), opacity=128):
    \"""Adds a text watermark to an image. Requires 'Pillow'.\"""
    try:
        with Image.open(image_path).convert("RGBA") as base:
            txt = Image.new("RGBA", base.size, (255, 255, 255, 0))
            fnt = ImageFont.load_default()
            d = ImageDraw.Draw(txt)
            d.text(position, text, font=fnt, fill=(255, 255, 255, opacity))
            out = Image.alpha_composite(base, txt)
            out.convert("RGB").save(output_path)
    except IOError as e:
        print(f"Error adding watermark: {e}")

if __name__ == "__main__":
    img = Image.new('RGB', (300, 200), color = 'purple')
    img.save('test_watermark.png')
    
    add_watermark('test_watermark.png', 'watermarked.png', text="© My Site")
    print("Added watermark to image.")
    
    os.remove('test_watermark.png')
    os.remove('watermarked.png')
