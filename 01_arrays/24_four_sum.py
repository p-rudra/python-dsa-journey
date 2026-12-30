# Question 24: 4Sum
#
# Given an integer array nums and an integer target,
# return all unique quadruplets [a, b, c, d] such that:
#
# a + b + c + d == target
#
# Requirements:
# 1. All four elements must come from different indices.
# 2. The result must not contain duplicate quadruplets.
# 3. Use sorting and the two-pointer technique.
# 4. Do not use four nested loops.
# 5. Aim for O(n^3) time complexity.
#
# Example 1:
# nums = [1, 0, -1, 0, -2, 2]
# target = 0
#
# Output:
# [
#     [-2, -1, 1, 2],
#     [-2, 0, 0, 2],
#     [-1, 0, 0, 1]
# ]
#
# Example 2:
# nums = [2, 2, 2, 2, 2]
# target = 8
#
# Output:
# [[2, 2, 2, 2]]

def four_sum(nums, target):
    result = []
    nums.sort()

    for i in range(len(nums) - 3):

        # Skip duplicate i values
        if i > 0 and nums[i] == nums[i - 1]:
            continue

        for j in range(i + 1, len(nums) - 2):

            # Skip duplicate j values
            if j > i + 1 and nums[j] == nums[j - 1]:
                continue

            left = j + 1
            right = len(nums) - 1

            while left < right:

                calculated_sum = nums[i] + nums[j] + nums[left] + nums[right]

                if calculated_sum < target:
                    left += 1

                elif calculated_sum > target:
                    right -= 1

                else:
                    result.append([
                        nums[i], nums[j], nums[left], nums[right]
                    ])

                    left += 1
                    right -= 1

                    # Skip duplicate left values
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1

                    # Skip duplicate right values
                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1

    return result


print(four_sum([1, 0, -1, 0, -2, 2], 0))
# Expected: [[-2, -1, 1, 2], [-2, 0, 0, 2], [-1, 0, 0, 1]]

print(four_sum([2, 2, 2, 2, 2], 8))
# Expected: [[2, 2, 2, 2]]

print(four_sum([0, 0, 0, 0, 0], 0))
# Expected: [[0, 0, 0, 0]]

print(four_sum([1, 2, 3, 4], 100))
# Expected: []

print(four_sum([-3, -1, 0, 2, 4, 5], 2))
# Expected: [[-3, -1, 2, 4]]

print(four_sum([-2, -1, -1, 1, 1, 2, 2], 0))
# Expected: [[-2, -1, 1, 2], [-1, -1, 1, 1]]