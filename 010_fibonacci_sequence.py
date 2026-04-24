
def fibonacci(n):
    \"""Generates the Fibonacci sequence up to n numbers.\"""
    a, b = 0, 1
    sequence = []
    while len(sequence) < n:
        sequence.append(a)
        a, b = b, a + b
    return sequence

if __name__ == "__main__":
    print(f"First 10 Fibonacci numbers: {fibonacci(10)}")
