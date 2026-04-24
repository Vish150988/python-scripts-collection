
def binary_search(sorted_list, item):
    \"""Performs a binary search on a sorted list.\"""
    low, high = 0, len(sorted_list) - 1
    while low <= high:
        mid = (low + high) // 2
        guess = sorted_list[mid]
        if guess == item:
            return mid
        if guess > item:
            high = mid - 1
        else:
            low = mid + 1
    return None

if __name__ == "__main__":
    my_list = [1, 3, 5, 7, 9]
    print(f"Index of 3 in {my_list}: {binary_search(my_list, 3)}")
    print(f"Index of -1 in {my_list}: {binary_search(my_list, -1)}")
