
def factorial(n):
    \"""Calculates the factorial of a non-negative integer.\"""
    if not isinstance(n, int) or n < 0: raise ValueError("Input must be a non-negative integer.")
    return 1 if n == 0 else n * factorial(n-1)

if __name__ == "__main__":
    print(f"Factorial of 5: {factorial(5)}")
