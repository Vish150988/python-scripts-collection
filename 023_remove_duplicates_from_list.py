
def remove_duplicates(input_list):
    \"""Removes duplicates from a list while preserving order.\"""
    return list(dict.fromkeys(input_list))

if __name__ == "__main__":
    my_list = [1, 2, 2, 3, 4, 3, 5]
    print(f"Original: {my_list}, Unique: {remove_duplicates(my_list)}")
