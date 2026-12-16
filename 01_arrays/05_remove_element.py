# Problem: Remove a Specific Element
#
# Given an array of integers and a target value, remove all
# occurrences of the target value in place.
#
# Return the number of elements that are not equal to the target.
#
# The first k positions of the original array must contain
# all elements that are not equal to the target.
#
# The relative order of the remaining elements should be maintained.
#
# Example 1:
# Input:  arr = [3, 2, 2, 3], target = 3
# Output: 2
# Modified Array: [2, 2, _, _]
#
# Example 2:
# Input:  arr = [0, 1, 2, 2, 3, 0, 4, 2], target = 2
# Output: 5
# Modified Array: [0, 1, 3, 0, 4, _, _, _]
#
# Example 3:
# Input:  arr = [1, 2, 3], target = 5
# Output: 3
# Modified Array: [1, 2, 3]
#
# Example 4:
# Input:  arr = [2, 2, 2], target = 2
# Output: 0
# Modified Array: [_, _, _]
#
# Constraints:
# 1. Do not create another array.
# 2. Do not use remove(), pop(), or filter().
# 3. Modify the original array in place.
# 4. Maintain the relative order of remaining elements.
# 5. Return the number of remaining elements.
# 6. Aim for O(n) time complexity.
#
# Time Complexity: O(n)
# Space Complexity: O(1)

arr = [2, 2, 2]
target  = 2
def remove_specific_element(arr,target):
    slow = 0

    for fast in range(len(arr)):
        if arr[fast]!=target:
            arr[slow],arr[fast] = arr[fast],arr[slow]
            slow+=1

    return slow


print(f"Modified Array: {remove_specific_element(arr,target)}")