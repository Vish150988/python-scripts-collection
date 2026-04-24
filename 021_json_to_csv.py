
import pandas as pd
import json

def json_to_csv(json_path, csv_path):
    \"""Converts a JSON file to a CSV file.\"""
    df = pd.read_json(json_path)
    df.to_csv(csv_path, index=False)

if __name__ == "__main__":
    json_data = [{'a': 1, 'b': 2}, {'a': 3, 'b': 4}]
    with open('test.json', 'w') as f:
        json.dump(json_data, f)
    
    json_to_csv('test.json', 'test.csv')
    print("Converted test.json to test.csv")
    
    # Cleanup
    os.remove('test.json')
    os.remove('test.csv')
