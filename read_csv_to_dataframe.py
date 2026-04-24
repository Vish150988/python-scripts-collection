
import pandas as pd
import os

def read_csv(file_path):
    \"""Reads a CSV file into a pandas DataFrame.\"""
    try:
        df = pd.read_csv(file_path)
        print(f"Successfully read {file_path}")
        return df
    except FileNotFoundError:
        print(f"Error: File not found at {file_path}")
        return None
    except Exception as e:
        print(f"An error occurred: {e}")
        return None

if __name__ == "__main__":
    # Example usage:
    # Create a dummy CSV for testing
    dummy_data = "col1,col2\n1,a\n2,b"
    with open("dummy.csv", "w") as f:
        f.write(dummy_data)

    df = read_csv("dummy.csv")
    if df is not None:
        print(df.head())
    
    # Clean up dummy file
    if os.path.exists("dummy.csv"):
        os.remove("dummy.csv")
