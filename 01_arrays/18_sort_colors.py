# Question 18: Sort Colors
#
# Given an array nums containing only 0, 1, and 2,
# sort the array in-place.
#
# The order must be:
# 0s first, then 1s, then 2s.
#
# Requirements:
# 1. Do not use sort() or sorted().
# 2. Solve using the three-pointer technique.
# 3. Use O(n) time complexity.
# 4. Use O(1) auxiliary space.
#
# Example 1:
# nums = [2, 0, 2, 1, 1, 0]
# Output: [0, 0, 1, 1, 2, 2]
#
# Example 2:
# nums = [2, 0, 1]
# Output: [0, 1, 2]



def sort_colors(nums):

    low = 0
    mid = 0
    high = len(nums) - 1

    while mid <= high:
        if nums[mid] == 0:
            nums[low],nums[mid] = nums[mid],nums[low]
            low+=1
            mid+=1
        elif nums[mid] == 1:
            mid+=1
        else:
            nums[high],nums[mid] = nums[mid],nums[high]
            high-=1

    return nums

# Test Case 1: All 2s before 0s
print(sort_colors([2, 2, 0, 0]))  
# Expected: [0, 0, 2, 2]

# Test Case 2: Alternating values
print(sort_colors([2, 0, 1, 2, 0, 1]))
# Expected: [0, 0, 1, 1, 2, 2]

# Test Case 3: 2 at the beginning
print(sort_colors([2, 1, 0, 1, 2, 0]))
# Expected: [0, 0, 1, 1, 2, 2]

# Test Case 4: 0 at the end
print(sort_colors([1, 2, 1, 0]))
# Expected: [0, 1, 1, 2]

# Test Case 5: Reverse order
print(sort_colors([2, 2, 1, 1, 0, 0]))
# Expected: [0, 0, 1, 1, 2, 2]

# Test Case 6: One 0, many 1s and 2s
print(sort_colors([1, 1, 2, 2, 0, 1, 2]))
# Expected: [0, 1, 1, 1, 2, 2, 2]

# Test Case 7: One 2, many 0s and 1s
print(sort_colors([0, 1, 0, 1, 2, 0, 1]))
# Expected: [0, 0, 0, 1, 1, 1, 2]

# Test Case 8: Mixed with repeated swaps
print(sort_colors([1, 2, 0, 2, 1, 0, 2, 0]))
# Expected: [0, 0, 0, 1, 1, 2, 2, 2]

# Test Case 9: Two elements
print(sort_colors([2, 0]))
# Expected: [0, 2]

# Test Case 10: Already sorted
print(sort_colors([0, 0, 1, 1, 2, 2]))
# Expected: [0, 0, 1, 1, 2, 2]