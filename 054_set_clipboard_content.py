
import pyperclip

def set_clipboard(text):
    \"""Sets the system clipboard content. Requires 'pyperclip'.\"""
    pyperclip.copy(text)
    print(f"Set clipboard to: '{text}'")

if __name__ == "__main__":
    set_clipboard("Hello from Python!")
