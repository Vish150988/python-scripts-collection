
import qrcode
import os

def create_qr_code(data, filename='qrcode.png'):
    \"""Creates a QR code image from data. Requires 'qrcode' and 'Pillow'.\"""
    img = qrcode.make(data)
    img.save(filename)
    print(f"QR code saved to {filename}")

if __name__ == "__main__":
    create_qr_code("https://www.google.com")
    if os.path.exists('qrcode.png'): os.remove('qrcode.png') # Cleanup
