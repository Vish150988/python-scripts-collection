
def factorial(n):
    \"""Calculates the factorial of a non-negative integer.\"""
    if not isinstance(n, int) or n < 0:
        raise ValueError("Input must be a non-negative integer.")
    if n == 0:
        return 1
    else:
        res = 1
        for i in range(1, n + 1):
            res *= i
        return res

if __name__ == "__main__":
    print(f"Factorial of 5: {factorial(5)}") # Expected: 120
    print(f"Factorial of 0: {factorial(0)}") # Expected: 1
    try:
        print(f"Factorial of -3: {factorial(-3)}")
    except ValueError as e:
        print(e)
    try:
        print(f"Factorial of 3.5: {factorial(3.5)}")
    except ValueError as e:
        print(e)
