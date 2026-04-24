
import pyautogui

def take_screenshot(output_path='screenshot.png'):
    \"""Takes a screenshot of the entire screen. Requires 'pyautogui' and 'Pillow'.\"""
    screenshot = pyautogui.screenshot()
    screenshot.save(output_path)
    print(f"Screenshot saved to {output_path}")

if __name__ == "__main__":
    # take_screenshot() # Uncomment to run
    print("This script takes a screenshot. Uncomment the last line to run.")
