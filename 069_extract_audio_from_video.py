
from moviepy.editor import VideoFileClip
import os

def extract_audio(video_path, audio_path='output_audio.mp3'):
    \"""Extracts audio from a video file. Requires 'moviepy'.\"""
    try:
        with VideoFileClip(video_path) as video:
            video.audio.write_audiofile(audio_path)
    except Exception as e:
        print(f"Error extracting audio: {e}")

if __name__ == "__main__":
    # You need a video file to test this script.
    print("This script requires a video file and the 'moviepy' library.")
