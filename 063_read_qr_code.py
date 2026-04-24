
from pyzbar.pyzbar import decode
from PIL import Image
import os
import qrcode

def read_qr_code(image_path):
    \"""Reads data from a QR code image. Requires 'pyzbar' and 'Pillow'.\"""
    try:
        with Image.open(image_path) as img:
            decoded_objects = decode(img)
            if not decoded_objects:
                return "No QR code found."
            return [obj.data.decode('utf-8') for obj in decoded_objects]
    except (IOError, ImportError) as e:
        return f"Error reading QR code: {e}"

if __name__ == "__main__":
    # Create a QR code to read
    qr_file = 'test_qr_to_read.png'
    qrcode.make("Hello from QR!").save(qr_file)
    
    data = read_qr_code(qr_file)
    print(f"Decoded data: {data}")
    
    if os.path.exists(qr_file): os.remove(qr_file) # Cleanup
