
import pandas as pd

def csv_to_json(csv_path, json_path):
    \"""Converts a CSV file to a JSON file (orient='records').\"""
    df = pd.read_csv(csv_path)
    df.to_json(json_path, orient='records', indent=4)

if __name__ == "__main__":
    csv_data = "col1,col2\n1,a\n2,b"
    with open("test.csv", "w") as f:
        f.write(csv_data)
        
    csv_to_json('test.csv', 'test.json')
    print("Converted test.csv to test.json")
    
    # Cleanup
    os.remove('test.csv')
    os.remove('test.json')
