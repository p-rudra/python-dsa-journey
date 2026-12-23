# Question 19: Intersection of Two Arrays II
#
# Given two integer arrays nums1 and nums2,
# return their intersection.
#
# Rules:
# 1. Each element in the result must appear in both arrays.
# 2. The number of occurrences must be the minimum
#    number of times it appears in either array.
# 3. The order of the result does not matter.
#
# Requirements:
# 1. Use sorting and the two-pointer technique.
# 2. Do not use set() or Counter.
# 3. Try to achieve O(n log n + m log m) time.
#
# Example 1:
# nums1 = [1, 2, 2, 1]
# nums2 = [2, 2]
# Output: [2, 2]
#
# Example 2:
# nums1 = [4, 9, 5]
# nums2 = [9, 4, 9, 8, 4]
# Output: [4, 9]


def intersection(nums1,nums2):
    nums1.sort()
    nums2.sort()

    p1 = 0
    p2 = 0
    result = []

    while p1 < len(nums1) and p2 < len(nums2):

        if nums1[p1] < nums2[p2]:
            p1+=1
        elif nums1[p1] > nums2[p2]:
            p2+=1
        else:
            result.append(nums1[p1])
            p1+=1
            p2+=1

    return result

print(intersection([1, 2, 2, 1], [2, 2]))
# [2, 2]

print(intersection([4, 9, 5], [9, 4, 9, 8, 4]))
# [4, 9] or [9, 4]

print(intersection([1, 1, 1], [1, 1]))
# [1, 1]

print(intersection([1, 2, 3], [4, 5, 6]))
# []

print(intersection([5, 5, 5], [5, 5, 5, 5]))
# [5, 5, 5]

print(intersection([], [1, 2, 3]))
# []

print(intersection([0, 0, 1, 2], [0, 0, 0, 2]))
# [0, 0, 2]

print(intersection([-3, -1, 0, 2], [-1, -1, 2, 3]))
# [-1, 2]
