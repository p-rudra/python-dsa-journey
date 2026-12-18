# Question 11: Container With Most Water
#
# Given an array of non-negative integers where each
# element represents the height of a vertical line,
# find two lines that together with the x-axis form a
# container that holds the maximum amount of water.
#
# Requirements:
# 1. Use the two-pointer technique.
# 2. Return the maximum area.
# 3. Do not use nested loops.
# 4. Do not modify the original array.
#
# Example 1:
# heights = [1, 8, 6, 2, 5, 4, 8, 3, 7]
# Output: 49
#
# Example 2:
# heights = [1, 1]
# Output: 1
#
# Example 3:
# heights = [4, 3, 2, 1, 4]
# Output: 16

heights = [4, 3, 2, 1, 4]
def max_area(heights):

    left = 0
    right = len(heights) - 1
    max_area = 0

    while left < right:
        calculated_area = min(heights[left],heights[right]) * (right - left)
        max_area = max(max_area,calculated_area)

        if heights[left] < heights[right]:
            left+=1
        else:
            right-=1


    return max_area

print(max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]))  # 49
print(max_area([1, 1]))                       # 1
print(max_area([4, 3, 2, 1, 4]))              # 16
print(max_area([1, 2, 1]))                    # 2
print(max_area([5]))                          # 0
print(max_area([]))                           # 0
print(max_area([0, 0, 0, 0]))                 # 0