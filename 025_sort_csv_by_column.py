
import pandas as pd

def sort_csv(file_path, column_name, output_path):
    \"""Sorts a CSV file by a specified column.\"""
    df = pd.read_csv(file_path)
    df_sorted = df.sort_values(by=column_name)
    df_sorted.to_csv(output_path, index=False)

if __name__ == "__main__":
    csv_data = "name,age\nBob,30\nAlice,25\nCharlie,35"
    with open("sort_test.csv", "w") as f: f.write(csv_data)
    
    sort_csv('sort_test.csv', 'age', 'sorted.csv')
    print("Sorted CSV by age into sorted.csv")
    
    # Cleanup
    os.remove('sort_test.csv')
    os.remove('sorted.csv')
