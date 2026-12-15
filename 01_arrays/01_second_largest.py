# Problem: Find the Second Largest Distinct Element
#
# Given an array of integers, find the second largest distinct element.
#
# Example 1:
# Input:  [12, 35, 1, 10, 34, 1]
# Output: 34
#
# Example 2:
# Input:  [10, 10, 5]
# Output: 5
#
# Example 3:
# Input:  [5, 5, 5]
# Output: None
#
# Constraints:
# 1. Do not use sort() or sorted().
# 2. Do not use max() or min().
# 3. The second largest element must be distinct.
# 4. Aim for O(n) time complexity.
#
# Time Complexity: O(n)
# Space Complexity: O(1)

arr = [5, 5, 5]

def second_largest(arr):
    largest = float('-inf')
    second_largest = float('-inf')

    for element in arr:
        if element > largest:
            second_largest = largest
            largest = element
        elif element > second_largest and element != largest:
            second_largest = element

    if second_largest == float('-inf'):
        return None
    else:
        return second_largest

print(f"Second Largest: {second_largest(arr)}")