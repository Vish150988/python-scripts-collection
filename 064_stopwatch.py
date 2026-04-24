
import time

def stopwatch():
    \"""A simple command-line stopwatch.\"""
    print("Stopwatch started. Press Enter to lap. Press Ctrl+C to stop.")
    start_time = time.time()
    lap_num = 1
    try:
        while True:
            input()
            lap_time = time.time()
            total_time = lap_time - start_time
            print(f"Lap #{lap_num}: {total_time:.2f}s")
            lap_num += 1
    except KeyboardInterrupt:
        end_time = time.time()
        print(f"\nStopwatch stopped. Total time: {end_time - start_time:.2f}s")

if __name__ == "__main__":
    # stopwatch() # Uncomment to run
    print("This script is an interactive stopwatch. Uncomment the last line to run.")
