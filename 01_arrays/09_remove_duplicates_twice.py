# Question 9: Remove Duplicates from Sorted Array II
#
# Given an integer array sorted in ascending order,
# modify it in-place so that each distinct element
# appears at most twice.
#
# Requirements:
# 1. Preserve the relative order of elements.
# 2. Modify the original array without creating another array.
# 3. Return k, the number of valid elements.
# 4. The first k positions must contain the final result.
#
# Example 1:
# arr = [1, 1, 1, 2, 2, 2, 3, 3, 4]
# Output: 7
# First k elements: [1, 1, 2, 2, 3, 3, 4]
#
# Example 2:
# arr = [1, 1, 2, 2, 3]
# Output: 5
# First k elements: [1, 1, 2, 2, 3]
#
# Example 3:
# arr = [5, 5, 5, 5]
# Output: 2
# First k elements: [5, 5]

arr = [5, 5, 5, 5]

def remove_duplicates_twice(arr):

    if len(arr) <= 2:
        return len(arr)

    slow = 2

    for fast in range(2, len(arr)):

        if arr[fast] != arr[slow - 2]:
            arr[slow] = arr[fast]
            slow += 1

    return slow

print(f"Remove Duplicates from Sorted Array II: {remove_duplicates_twice(arr)}")