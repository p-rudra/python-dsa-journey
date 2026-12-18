# Question 12: Trapping Rain Water
#
# Given an array representing the elevation map where
# each element represents the height of a bar, calculate
# how much rainwater can be trapped after raining.
#
# Requirements:
# 1. Use the two-pointer technique.
# 2. Use O(n) time complexity.
# 3. Use O(1) auxiliary space.
# 4. Do not modify the original array.
#
# Example 1:
# heights = [4, 2, 0, 3, 2, 5]
# Output: 9
#
# Example 2:
# heights = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]
# Output: 6
#
# Example 3:
# heights = [3, 0, 2, 0, 4]
# Output: 7


heights = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]

def trap(heights):

    left = 0
    right = len(heights) - 1

    left_max = 0
    right_max = 0

    water = 0

    while left < right:

        if heights[left] <=heights[right]:

            if heights[left] >= left_max:
                left_max = heights[left]
            else:
                water+= left_max - heights[left]

            left+=1
        else:

            if heights[right] >=right_max:
                right_max = heights[right]
            else:
                water+=right_max - heights[right]

            right-=1

    return water


print(f"Water to be stored : {trap(heights)}")