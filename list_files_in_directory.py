
import os

def list_files(directory_path, extension=None):
    \"""Lists files in a given directory, optionally filtered by extension.\"""
    try:
        files = [f for f in os.listdir(directory_path) if os.path.isfile(os.path.join(directory_path, f))]
        if extension:
            files = [f for f in files if f.endswith(extension)]
        return files
    except FileNotFoundError:
        print(f"Error: Directory not found at {directory_path}")
        return []
    except Exception as e:
        print(f"An error occurred: {e}")
        return []

if __name__ == "__main__":
    # Create some dummy files for testing
    temp_dir = "temp_list_dir"
    if not os.path.exists(temp_dir):
        os.mkdir(temp_dir)
    with open(os.path.join(temp_dir, "test1.txt"), "w") as f: f.write("test")
    with open(os.path.join(temp_dir, "test2.py"), "w") as f: f.write("test")
    with open(os.path.join(temp_dir, "test3.csv"), "w") as f: f.write("test")

    print("Files in current directory:", list_files("."))
    print("Python files in current directory:", list_files(".", ".py"))
    print("Files in 'temp_list_dir':", list_files(temp_dir))
    print("CSV files in 'temp_list_dir':", list_files(temp_dir, ".csv"))
    
    # Clean up dummy files and directory
    if os.path.exists(os.path.join(temp_dir, "test1.txt")): os.remove(os.path.join(temp_dir, "test1.txt"))
    if os.path.exists(os.path.join(temp_dir, "test2.py")): os.remove(os.path.join(temp_dir, "test2.py"))
    if os.path.exists(os.path.join(temp_dir, "test3.csv")): os.remove(os.path.join(temp_dir, "test3.csv"))
    if os.path.exists(temp_dir): os.rmdir(temp_dir)
