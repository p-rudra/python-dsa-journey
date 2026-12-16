# Problem: Move Negative Numbers to One Side
#
# Given an array of integers, rearrange the array so that all
# negative numbers appear before all non-negative numbers.
#
# The relative order of elements does not need to be maintained.
#
# Modify the original array in place.
#
# Example 1:
# Input:  [-1, 2, -3, 4, -5, 6]
# Output: [-1, -5, -3, 4, 2, 6]
#
# Example 2:
# Input:  [1, 2, 3, 4]
# Output: [1, 2, 3, 4]
#
# Example 3:
# Input:  [-1, -2, -3, -4]
# Output: [-1, -2, -3, -4]
#
# Example 4:
# Input:  [0, -1, 2, -3, 0]
# Output: [-1, -3, 2, 0, 0]
#
# Constraints:
# 1. Do not create another array.
# 2. Do not use sorting.
# 3. Modify the original array in place.
# 4. All negative numbers must appear before non-negative numbers.
# 5. Relative order does not need to be maintained.
# 6. Aim for O(n) time complexity.
#
# Time Complexity: O(n)
# Space Complexity: O(1)

arr = [-1, 2, -3, 4, -5, 6]

def move_negatives(arr):
    slow = 0

    for fast in range(len(arr)):

        if arr[fast] < 0:
            arr[slow],arr[fast] = arr[fast],arr[slow]
            slow+=1

    return arr

print(f"Modified array : {move_negatives(arr)}")


def second_way(arr):
    left = 0
    right = len(arr) - 1

    while left < right:

        while left < right and arr[left] < 0:
            left += 1

        while left < right and arr[right] >= 0:
            right -= 1

        if left < right:
            arr[left], arr[right] = arr[right], arr[left]

    return arr

print(f"Modified Array : {second_way(arr)}")