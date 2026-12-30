# Question 23: 3Sum Closest
#
# Given an integer array nums and an integer target,
# find three integers in nums whose sum is closest to target.
#
# Return the sum of those three integers.
#
# You may assume that each input has exactly one solution.
#
# Requirements:
# 1. Use sorting and the two-pointer technique.
# 2. Do not use three nested loops.
# 3. Aim for O(n^2) time complexity.
#
# Example 1:
# nums = [-1, 2, 1, -4]    -4 -1 1 2
# target = 1
# Output: 2
#
# Example 2:
# nums = [0, 0, 0]
# target = 1
# Output: 0
#
# Example 3:
# nums = [1, 1, 1, 0]
# target = 100
# Output: 3


def three_sum_closest(nums, target):
    min_sum = float('inf')
    element = 0

    nums.sort()

    for i in range(len(nums) - 2):

        if i > 0 and nums[i] == nums[i - 1]:
            continue

        left = i + 1
        right = len(nums) - 1

        while left < right:

            calculated_sum = nums[i] + nums[left] + nums[right]

            if abs(calculated_sum - target) < min_sum:
                min_sum = abs(calculated_sum - target)
                element = calculated_sum

            if calculated_sum < target:
                left += 1

            elif calculated_sum > target:
                right -= 1

            else:
                return calculated_sum

    return element
# Test Case 1: Basic example
print(three_sum_closest([-1, 2, 1, -4], 1))
# Expected: 2

# Test Case 2: All zeros
print(three_sum_closest([0, 0, 0], 1))
# Expected: 0

# Test Case 3: Exact target match
print(three_sum_closest([1, 2, 3, 4], 6))
# Expected: 6

# Test Case 4: All positive numbers
print(three_sum_closest([1, 2, 5, 10, 11], 12))
# Expected: 13

# Test Case 5: All negative numbers
print(three_sum_closest([-8, -5, -3, -1], -10))
# Expected: -10

# Test Case 6: Mixed positive and negative
print(three_sum_closest([-5, -2, 0, 1, 4, 8], 3))
# Expected: 3

# Test Case 7: Duplicate values
print(three_sum_closest([1, 1, 1, 0], 100))
# Expected: 3

# Test Case 8: Negative target
print(three_sum_closest([-4, -1, 1, 2], -5))
# Expected: -4

# Test Case 9: Target larger than every possible sum
print(three_sum_closest([1, 2, 3, 4], 100))
# Expected: 9

# Test Case 10: Target smaller than every possible sum
print(three_sum_closest([1, 2, 3, 4], -100))
# Expected: 6

# Test Case 11: Multiple duplicates
print(three_sum_closest([0, 2, 1, -3, 1, 2], 1))
# Expected: 0

# Test Case 12: Larger values
print(three_sum_closest([100, 200, 300, 400, 500], 850))
# Expected: 900

