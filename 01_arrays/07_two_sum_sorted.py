# Question 7: Two Sum in a Sorted Array
#
# Given an array of integers sorted in ascending order
# and a target value, find two numbers whose sum equals
# the target.
#
# Requirements:
# 1. Use the two-pointer technique.
# 2. Return the pair of numbers if found.
# 3. Return None if no valid pair exists.
# 4. Do not use nested loops.
#
# Example:
# arr = [1, 2, 4, 6, 8, 9]
# target = 10
# Output: (1, 9)
#
# Example:
# arr = [1, 3, 5, 7]
# target = 20
# Output: None

arr = [1, 3, 5, 7]
target = 20

def sum_in_sorted_array(arr,target):
    left = 0
    right = len(arr) - 1

    while left < right:
        calculated_sum = arr[left] + arr[right]

        if calculated_sum == target:
            return arr[left],arr[right]
        elif calculated_sum < target:
            left+=1
        else:
            right-=1

    return None

print(sum_in_sorted_array([1, 2, 4, 6, 8, 9], 10))  # (1, 9)
print(sum_in_sorted_array([1, 3, 5, 7], 20))        # None
print(sum_in_sorted_array([2, 2, 2, 2], 4))         # (2, 2)
print(sum_in_sorted_array([], 10))                  # None
print(sum_in_sorted_array([5], 10))                 # None
print(sum_in_sorted_array([-5, -2, 0, 3, 8], 3))   # (-5, 8)
