
from PIL import Image
from PIL.ExifTags import TAGS

def get_exif_data(image_path):
    \"""Extracts EXIF data from an image file. Requires 'Pillow'.\"""
    try:
        with Image.open(image_path) as img:
            exif_data = img._getexif()
            if exif_data is not None:
                return {TAGS.get(tag, tag): value for tag, value in exif_data.items()}
    except (IOError, AttributeError):
        return {}
    return {}

if __name__ == "__main__":
    # Most images on the web have EXIF data stripped. This will likely return empty.
    # Try with a photo directly from a camera.
    print("This script extracts EXIF data from photos. Create a dummy file to test.")
    img = Image.new('RGB', (100, 100))
    img.save('no_exif.jpg')
    print(f"EXIF data for no_exif.jpg: {get_exif_data('no_exif.jpg')}")
    os.remove('no_exif.jpg')
