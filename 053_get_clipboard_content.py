
import pyperclip

def get_clipboard():
    \"""Gets content from the system clipboard. Requires 'pyperclip'.\"""
    return pyperclip.paste()

if __name__ == "__main__":
    # To test, copy some text to your clipboard before running.
    print(f"Clipboard content: '{get_clipboard()}'")
