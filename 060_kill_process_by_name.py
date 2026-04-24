
import os
import psutil

def kill_process(process_name):
    \"""Kills a process by its name. Requires 'psutil'.\"""
    killed = False
    for proc in psutil.process_iter(['pid', 'name']):
        if proc.info['name'].lower() == process_name.lower():
            try:
                p = psutil.Process(proc.info['pid'])
                p.kill()
                print(f"Killed process {process_name} (PID: {proc.info['pid']})")
                killed = True
            except (psutil.NoSuchProcess, psutil.AccessDenied) as e:
                print(f"Could not kill process {proc.info['pid']}: {e}")
    if not killed:
        print(f"Process '{process_name}' not found.")

if __name__ == "__main__":
    # Be very careful with this!
    # Example: kill_process('notepad.exe') # On Windows
    # Example: kill_process('TextEdit') # On macOS
    print("This script can kill processes. Use with caution.")
