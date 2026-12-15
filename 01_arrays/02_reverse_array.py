# Problem: Reverse an Array In Place
#
# Given an array of integers, reverse the array without using
# any built-in reverse methods or slicing.
#
# Example 1:
# Input:  [1, 2, 3, 4, 5]
# Output: [5, 4, 3, 2, 1]
#
# Example 2:
# Input:  [10, 20, 30, 40]
# Output: [40, 30, 20, 10]
#
# Example 3:
# Input:  [5]
# Output: [5]
#
# Constraints:
# 1. Do not use reverse().
# 2. Do not use slicing ([::-1]).
# 3. Modify the original array (in place).
# 4. Aim for O(n) time complexity.
#
# Time Complexity: O(n)
# Space Complexity: O(1)

arr = [1, 2, 3, 4, 5]

def reverse_array(arr):
    left = 0
    right = len(arr) - 1

    while left < right:
        arr[left],arr[right] = arr[right],arr[left]
        left+=1
        right-=1

    return arr

print(f"Reversed Array : {reverse_array(arr)}")