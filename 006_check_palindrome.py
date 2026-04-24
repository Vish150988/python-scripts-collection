
def is_palindrome(s):
    \"""Checks if a string is a palindrome (reads the same forwards and backwards).\"""
    s = ''.join(filter(str.isalnum, s)).lower()
    return s == s[::-1]

if __name__ == "__main__":
    print(f"'A man, a plan, a canal: Panama' is a palindrome: {is_palindrome('A man, a plan, a canal: Panama')}")
    print(f"'hello' is a palindrome: {is_palindrome('hello')}")
