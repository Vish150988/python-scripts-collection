
from collections import Counter

def calculate_mean(numbers):
    \"""Calculates the mean (average) of a list of numbers.\"""
    return sum(numbers) / len(numbers) if numbers else 0

def calculate_median(numbers):
    \"""Calculates the median of a list of numbers.\"""
    if not numbers: return 0
    sorted_nums = sorted(numbers)
    mid = len(sorted_nums) // 2
    if len(sorted_nums) % 2 == 0:
        return (sorted_nums[mid - 1] + sorted_nums[mid]) / 2
    else:
        return sorted_nums[mid]

def calculate_mode(numbers):
    \"""Calculates the mode(s) of a list of numbers.\"""
    if not numbers: return []
    counts = Counter(numbers)
    max_count = max(counts.values())
    return [num for num, count in counts.items() if count == max_count]

if __name__ == "__main__":
    data = [1, 2, 2, 3, 4, 5, 5, 5, 6]
    print(f"Data: {data}")
    print(f"Mean: {calculate_mean(data)}")
    print(f"Median: {calculate_median(data)}")
    print(f"Mode: {calculate_mode(data)}")
