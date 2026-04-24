
def reverse_string(s):
    \"""Reverses a given string.\"""
    return s[::-1]

if __name__ == "__main__":
    original = "hello"
    reversed_str = reverse_string(original)
    print(f"Original: '{original}', Reversed: '{reversed_str}'")

    original = "Python"
    reversed_str = reverse_string(original)
    print(f"Original: '{original}', Reversed: '{reversed_str}'")
