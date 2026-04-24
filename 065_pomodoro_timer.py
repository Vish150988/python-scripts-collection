
import time

def pomodoro(work_minutes=25, break_minutes=5):
    \"""A simple Pomodoro timer.\"""
    print("Pomodoro timer started. Time for work!")
    try:
        time.sleep(work_minutes * 60)
        print("\nWork session over! Time for a break.")
        time.sleep(break_minutes * 60)
        print("\nBreak over! Back to work.")
    except KeyboardInterrupt:
        print("\nTimer stopped.")

if __name__ == "__main__":
    # pomodoro(1, 1) # Example with 1-minute intervals
    print("This script is a Pomodoro timer. Uncomment the last line to run.")
