# Question 21: Count Pairs With a Given Sum
#
# Given an integer array arr and an integer target,
# count the number of unique index pairs (i, j)
# such that:
#
# i < j
# arr[i] + arr[j] == target
#
# Requirements:
# 1. Use sorting and the two-pointer technique.
# 2. Do not use set(), Counter, or nested loops.
# 3. Handle duplicate values correctly.
# 4. Return the total number of valid index pairs.
#
# Example 1:
# arr = [1, 5, 7, -1, 5]
# target = 6
# Output: 3
#
# Example 2:
# arr = [1, 1, 1, 1]
# target = 2
# Output: 6
#
# Example 3:
# arr = [1, 1, 1, 5, 5]
# target = 6
# Output: 6

def count_pairs(arr,target):
    left = 0
    right = len(arr) - 1
    count = 0

    arr.sort()

    while left < right:
        element_sum = arr[left] + arr[right]

        if element_sum < target:
            left+=1
        elif element_sum > target:
            right-=1
        else:

            if arr[left] == arr[right]:
                n = right - left + 1
                count+= (n*(n-1))//2
                break
            
            left_count = 1
            right_count = 1

            while left + 1 < right and arr[left] == arr[left+1]:
                left_count+=1
                left+=1
            
            while right - 1 > left and arr[right] == arr[right-1]:
                right_count+=1
                right-=1

            count+= left_count * right_count
            left+=1
            right-=1

    return count




print(count_pairs([1, 5, 7, -1, 5], 6))
# 3

print(count_pairs([1, 1, 1, 1], 2))
# 6

print(count_pairs([1, 1, 1, 5, 5], 6))
# 6

print(count_pairs([1, 2, 3, 4, 5], 10))
# 0

print(count_pairs([2, 2, 2, 2, 2], 4))
# 10

print(count_pairs([-3, -2, -1, 0, 1, 2, 3], 0))
# 3

print(count_pairs([], 5))
# 0

print(count_pairs([0, 0, 0, 0], 0))
# 6

print(count_pairs([1, 2, 2, 2, 3], 4))
# 3