
from playsound import playsound
import os

def play_sound(file_path):
    \"""Plays a sound file (MP3, WAV). Requires 'playsound'.\"""
    try:
        playsound(file_path)
    except Exception as e:
        print(f"Error playing sound: {e}")

if __name__ == "__main__":
    # You need a sound file to test this script.
    print("This script requires a sound file and the 'playsound' library.")
