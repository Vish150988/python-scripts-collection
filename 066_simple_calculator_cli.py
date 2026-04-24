
def calculator():
    \"""A simple command-line calculator.\"""
    while True:
        expression = input("Enter calculation (or 'quit'): ")
        if expression.lower() == 'quit':
            break
        try:
            # Safe eval
            result = eval(expression, {"__builtins__": None}, {})
            print(f"Result: {result}")
        except Exception as e:
            print(f"Invalid expression: {e}")

if __name__ == "__main__":
    # calculator() # Uncomment to run
    print("This script is a simple calculator. Uncomment the last line to run.")
