# Question 15: Merge Sorted Array
#
# You are given two integer arrays nums1 and nums2, sorted in
# non-decreasing order, and two integers m and n representing
# the number of valid elements in nums1 and nums2.
#
# Merge nums2 into nums1 as one sorted array.
#
# nums1 has a length of m + n, where the first m elements are
# the elements that should be merged, and the last n elements
# are set to 0 and should be ignored.
#
# nums2 has a length of n.
#
# Requirements:
# 1. Modify nums1 in-place.
# 2. Do not return a new array.
# 3. Do not use sorted() or sort().
# 4. Aim for O(m + n) time complexity.
#
# Example 1:
# nums1 = [1, 2, 3, 0, 0, 0]
# m = 3
# nums2 = [2, 5, 6]
# n = 3
# Output: nums1 = [1, 2, 2, 3, 5, 6]
#
# Example 2:
# nums1 = [1]
# m = 1
# nums2 = []
# n = 0
# Output: nums1 = [1]
#
# Example 3:
# nums1 = [0]
# m = 0
# nums2 = [1]
# n = 1
# Output: nums1 = [1]



def merge(nums1, m, nums2, n):

    p1 = m - 1
    p2 = n - 1
    write = m+n-1

    while p1 >=0 and p2 >=0:

        if nums1[p1] > nums2[p2]:
            nums1[write] = nums1[p1]
            p1-=1
        else:
            nums1[write] = nums2[p2]
            p2-=1

        write-=1

    while p2 >= 0:
        nums1[write] = nums2[p2]
        p2-=1
        write-=1

    return nums1

# Test Case 1: Both arrays contain duplicates
nums1 = [1, 2, 2, 0, 0, 0]
m = 3
nums2 = [2, 2, 3]
n = 3
print(f"Merge Array: {merge(nums1, m, nums2, n)}")
# Expected nums1: [1, 2, 2, 2, 2, 3]


# Test Case 2: nums1 contains only larger values
nums1 = [4, 5, 6, 0, 0, 0]
m = 3
nums2 = [1, 2, 3]
n = 3
print(f"Merge Array: {merge(nums1, m, nums2, n)}")
# Expected nums1: [1, 2, 3, 4, 5, 6]


# Test Case 3: nums2 contains only larger values
nums1 = [1, 2, 3, 0, 0, 0]
m = 3
nums2 = [7, 8, 9]
n = 3
print(f"Merge Array: {merge(nums1, m, nums2, n)}")
# Expected nums1: [1, 2, 3, 7, 8, 9]


# Test Case 4: Negative numbers
nums1 = [-5, -3, -1, 0, 0, 0]
m = 3
nums2 = [-4, -2, 0]
n = 3
print(f"Merge Array: {merge(nums1, m, nums2, n)}")
# Expected nums1: [-5, -4, -3, -2, -1, 0]


# Test Case 5: Empty nums1 valid portion
nums1 = [0, 0, 0]
m = 0
nums2 = [1, 2, 3]
n = 3
print(f"Merge Array: {merge(nums1, m, nums2, n)}")
# Expected nums1: [1, 2, 3]


# Test Case 6: Empty nums2
nums1 = [1, 3, 5]
m = 3
nums2 = []
n = 0
print(f"Merge Array: {merge(nums1, m, nums2, n)}")
# Expected nums1: [1, 3, 5]


# Test Case 7: Both arrays contain zeros as valid values
nums1 = [0, 2, 0, 0]
m = 2
nums2 = [0, 1]
n = 2
print(f"Merge Array: {merge(nums1, m, nums2, n)}")
# Expected nums1: [0, 0, 1, 2]


# Test Case 8: Single element in each array
nums1 = [2, 0]
m = 1
nums2 = [1]
n = 1
print(f"Merge Array: {merge(nums1, m, nums2, n)}")
# Expected nums1: [1, 2]

nums1 = [4, 5, 6, 0, 0, 0]
m = 3
nums2 = [1, 2, 3]
n = 3
print(f"Merge Array: {merge(nums1,m,nums2,n)}")