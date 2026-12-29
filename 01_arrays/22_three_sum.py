# Question 22: 3Sum
#
# Given an integer array nums, return all unique triplets
# [nums[i], nums[j], nums[k]] such that:
#
# i != j, i != k, j != k
# nums[i] + nums[j] + nums[k] == 0
#
# Requirements:
# 1. Use sorting and the two-pointer technique.
# 2. Return only unique triplets.
# 3. Do not use the same element index more than once.
# 4. Aim for O(n^2) time complexity.
#
# Example 1:
# nums = [-1, 0, 1, 2, -1, -4]
# Output = [[-1, -1, 2], [-1, 0, 1]]
#
# Example 2:
# nums = [0, 1, 1]
# Output = []
#
# Example 3:
# nums = [0, 0, 0]
# Output = [[0, 0, 0]]

def three_sum(nums):
    result = []
    nums.sort()

    for i in range(len(nums) - 2):

        # Skip duplicate fixed values
        if i > 0 and nums[i] == nums[i - 1]:
            continue

        # No possible triplet can sum to zero
        if nums[i] > 0:
            break

        left = i + 1
        right = len(nums) - 1

        while left < right:

            total = nums[i] + nums[left] + nums[right]

            if total < 0:
                left += 1

            elif total > 0:
                right -= 1

            else:
                result.append([nums[i], nums[left], nums[right]])

                left += 1
                right -= 1

                # Skip duplicate left values
                while left < right and nums[left] == nums[left - 1]:
                    left += 1

                # Skip duplicate right values
                while left < right and nums[right] == nums[right + 1]:
                    right -= 1

    return result



print(three_sum([-1, 0, 1, 2, -1, -4]))
# [[-1, -1, 2], [-1, 0, 1]]

print(three_sum([0, 1, 1]))
# []

print(three_sum([0, 0, 0]))
# [[0, 0, 0]]

print(three_sum([0, 0, 0, 0]))
# [[0, 0, 0]]

print(three_sum([-2, 0, 1, 1, 2]))
# [[-2, 0, 2], [-2, 1, 1]]

print(three_sum([-1, -1, 2, 2]))
# [[-1, -1, 2]]

print(three_sum([1, 2, -2, -1]))
# []

print(three_sum([-4, -2, -2, -2, 0, 1, 2, 3]))
# [[-4, 1, 3], [-2, 0, 2]