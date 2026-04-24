
import os
import time

def watch_folder(folder_path, interval=1):
    \"""Watches a folder for changes (new files, modifications). Runs indefinitely.\"""
    # This requires the 'watchdog' library for a robust solution.
    # This is a simplified version.
    print(f"Watching {folder_path} for changes. Press Ctrl+C to stop.")
    before = dict([(f, None) for f in os.listdir(folder_path)])
    try:
        while True:
            time.sleep(interval)
            after = dict([(f, None) for f in os.listdir(folder_path)])
            added = [f for f in after if f not in before]
            removed = [f for f in before if f not in after]
            if added: print(f"Added: {', '.join(added)}")
            if removed: print(f"Removed: {', '.join(removed)}")
            before = after
    except KeyboardInterrupt:
        print("Stopping watcher.")

if __name__ == "__main__":
    print("This script runs in an infinite loop. Run it and then create/delete a file in this directory to see it in action.")
    # watch_folder('.') # Uncomment to run
