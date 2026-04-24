
import schedule
import time

def job():
    print("Executing scheduled job...")

def schedule_task():
    \"""Schedules a task to run periodically. Requires 'schedule'.\"""
    # Example: run 'job' every 10 seconds
    schedule.every(10).seconds.do(job)
    
    print("Scheduler started. Job will run every 10 seconds. Press Ctrl+C to stop.")
    try:
        while True:
            schedule.run_pending()
            time.sleep(1)
    except KeyboardInterrupt:
        print("Stopping scheduler.")

if __name__ == "__main__":
    # schedule_task() # Uncomment to run
    print("This script runs a job every 10 seconds. Uncomment the last line to run.")
