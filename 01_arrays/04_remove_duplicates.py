# Problem: Remove Duplicates from a Sorted Array
#
# Given a sorted array of integers, remove all duplicate elements
# in place so that each element appears only once.
#
# Maintain the relative order of the unique elements.
#
# Return the number of unique elements (k).
#
# The first k positions of the original array must contain
# the unique elements in sorted order.
#
# Example 1:
# Input:  [1, 1, 2]
# Output: 2
# Modified Array: [1, 2, _]
#
# Example 2:
# Input:  [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
# Output: 5
# Modified Array: [0, 1, 2, 3, 4, _, _, _, _, _]
#
# Example 3:
# Input:  [1, 2, 3, 4]
# Output: 4
# Modified Array: [1, 2, 3, 4]
#
# Example 4:
# Input:  [5, 5, 5, 5]
# Output: 1
# Modified Array: [5, _, _, _]
#
# Constraints:
# 1. The input array is already sorted.
# 2. Do not create another array.
# 3. Do not use set() or dict().
# 4. Modify the original array in place.
# 5. Return the number of unique elements.
# 6. Aim for O(n) time complexity.
#
# Time Complexity: O(n)
# Space Complexity: O(1)

arr = [5,5,5,5]

def remove_duplicates(arr):
    if not arr:
        return 0

    slow = 0

    for fast in range(1, len(arr)):
        if arr[slow] != arr[fast]:
            slow += 1
            arr[slow] = arr[fast]

    return slow + 1

print(f"Remove duplicates: {remove_duplicates(arr)}")