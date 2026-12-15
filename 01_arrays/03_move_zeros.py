# Problem: Move All Zeros to the End
#
# Given an array of integers, move all zeros to the end
# while maintaining the relative order of non-zero elements.
#
# Modify the original array in place.
#
# Example 1:
# Input:  [0, 1, 0, 3, 12]
# Output: [1, 3, 12, 0, 0]
#
# Example 2:
# Input:  [0, 0, 1, 2, 3]
# Output: [1, 2, 3, 0, 0]
#
# Example 3:
# Input:  [1, 2, 3]
# Output: [1, 2, 3]
#
# Example 4:
# Input:  [0, 0, 0]
# Output: [0, 0, 0]
#
# Constraints:
# 1. Do not create another array.
# 2. Do not use sorting.
# 3. Modify the original array in place.
# 4. Maintain the relative order of non-zero elements.
# 5. Aim for O(n) time complexity.
#
# Time Complexity: O(n)
# Space Complexity: O(1)


arr = [0, 0, 0]

def move_zeroes(arr):
    slow = 0

    for fast in range(len(arr)):

        if arr[fast]!=0:
            arr[slow],arr[fast] = arr[fast],arr[slow]
            slow+=1

    return arr


print(f"Change in array: {move_zeroes(arr)}") 