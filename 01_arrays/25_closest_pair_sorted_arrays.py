# Question 26: Closest Pair from Two Sorted Arrays
#
# Given two sorted arrays arr1 and arr2,
# and an integer target x,
# find one element from each array such that
# their sum is closest to x.
#
# Return the pair [arr1[i], arr2[j]].
#
# If multiple pairs have the same absolute difference,
# return the pair with the smaller arr1 element.
#
# Requirements:
# 1. Both arrays are sorted in ascending order.
# 2. Use two pointers.
# 3. Do not use nested loops.
# 4. Aim for O(n + m) time complexity.
#
# Example 1:
# arr1 = [1, 4, 5, 7]
# arr2 = [10, 20, 30, 40]
# x = 32
# Output: [1, 30]
#
# Example 2:
# arr1 = [1, 2, 3]
# arr2 = [4, 5, 6]
# x = 8
# Output: [2, 6]
#
# Example 3:
# arr1 = [5, 10, 15]
# arr2 = [20, 25, 30]
# x = 28
# Output: [5, 20]

def closest_pair(arr1, arr2, x):
    possible_pair = None
    difference = float('inf')

    left = 0
    right = len(arr2) - 1

    while left < len(arr1) and right >= 0:

        calculated_sum = arr1[left] + arr2[right]
        current_difference = abs(calculated_sum - x)

        if current_difference < difference:
            difference = current_difference
            possible_pair = [arr1[left], arr2[right]]

        if calculated_sum > x:
            right -= 1

        elif calculated_sum < x:
            left += 1

        else:
            return [arr1[left], arr2[right]]

    return possible_pair





print(closest_pair([1, 4, 5, 7], [10, 20, 30, 40], 32))
# Expected: [1, 30]

print(closest_pair([1, 2, 3], [4, 5, 6], 8))
# Expected: [2, 6]

print(closest_pair([5, 10, 15], [20, 25, 30], 28))
# Expected: [5, 25]

print(closest_pair([1, 3, 5], [2, 4, 6], 7))
# Expected: [1, 6]

print(closest_pair([-5, -2, 0, 3], [1, 4, 8], 2))
# Expected: [-2, 4]

print(closest_pair([1, 2, 3], [10, 20, 30], 100))
# Expected: [3, 30]