
import time

class Timer:
    \"""Context manager to measure execution time of a code block.\"""
    def __enter__(self):
        self.start = time.perf_counter()
        return self

    def __exit__(self, *args):
        self.end = time.perf_counter()
        self.interval = self.end - self.start
        print(f"Execution time: {self.interval:.4f} seconds")

if __name__ == "__main__":
    with Timer():
        # Code to measure
        time.sleep(1.5)
    print("Block finished.")
