
def is_prime(n):
    \"""Checks if a number is a prime number.\"""
    if n <= 1: return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

if __name__ == "__main__":
    print(f"Is 29 prime? {is_prime(29)}")
    print(f"Is 15 prime? {is_prime(15)}")
