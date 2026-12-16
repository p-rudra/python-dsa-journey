# Question 8: Find a Pair With a Given Difference
#
# Given an array of integers sorted in ascending order
# and a target difference, find two elements whose
# absolute difference equals the target.
#
# Requirements:
# 1. Use the two-pointer technique.
# 2. Return the pair of numbers if found.
# 3. Return None if no valid pair exists.
# 4. Do not use nested loops.
#
# Example:
# arr = [1, 3, 5, 8, 10, 12]
# target = 4
# Output: (1, 5)
#
# Example:
# arr = [1, 3, 5, 8, 10, 12]
# target = 20
# Output: None

arr = [1, 5, 8, 10, 12]
target = 2

def find_pair(arr,target):
    left = 0
    right = len(arr) - 1

    while left < right:
        calculated_difference = arr[right] - arr[left]

        if calculated_difference == target:
            return arr[left],arr[right]
        elif calculated_difference < target:
            left+=1
        else:
            right-=1

    return None

print(f"Pair with difference: {find_pair(arr,target)}")


def second_way(arr, target):
    if target < 0:
        return None

    left = 0
    right = 1

    while right < len(arr):

        if left == right:
            right += 1
            continue

        calculated_difference = arr[right] - arr[left]

        if calculated_difference == target:
            return arr[left], arr[right]

        elif calculated_difference < target:
            right += 1

        else:
            left += 1

    return None


arr = [1, 5, 8, 10, 12]
target = 2

print(second_way(arr, target))

print(second_way([1, 3, 5, 8, 10, 12], 4))  # (1, 5)
print(second_way([1, 3, 4, 6, 9], 2))       # (1, 3)
print(second_way([1, 2, 4, 7, 10], 3))      # (1, 4)
print(second_way([1, 2, 3, 4], 10))         # None
print(second_way([2, 2, 2, 2], 0))          # (2, 2)
