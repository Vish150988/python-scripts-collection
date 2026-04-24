
from gtts import gTTS
import os

def text_to_speech(text, filename='output.mp3', lang='en'):
    \"""Converts text to speech and saves as an MP3 file. Requires 'gTTS'.\"""
    try:
        tts = gTTS(text=text, lang=lang)
        tts.save(filename)
        print(f"Saved speech to {filename}")
    except Exception as e:
        print(f"Error during text-to-speech conversion: {e}")

if __name__ == "__main__":
    text_to_speech("Hello, this is a test of text to speech.")
    # You can play 'output.mp3' to hear the result
    if os.path.exists('output.mp3'): os.remove('output.mp3') # Cleanup
