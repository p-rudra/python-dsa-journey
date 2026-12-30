# Question 27: Merge Three Sorted Arrays Without Duplicates
#
# Given three arrays arr1, arr2, and arr3,
# all sorted in ascending order,
# merge them into one sorted array.
#
# The resulting array must contain only unique elements.
#
# Requirements:
# 1. Use three pointers.
# 2. Do not use set() or sorting on the final result.
# 3. Maintain ascending order.
# 4. Avoid duplicate elements.
# 5. Aim for O(n + m + p) time complexity.
#
# Example 1:
# arr1 = [1, 2, 3, 4, 5]
# arr2 = [1, 2, 3, 6]
# arr3 = [2, 3, 4, 7]
# Output = [1, 2, 3, 4, 5, 6, 7]
#
# Example 2:
# arr1 = [1, 5, 10]
# arr2 = [2, 5, 8]
# arr3 = [3, 5, 9]
# Output = [1, 2, 3, 5, 8, 9, 10]

def merge_three_sorted(arr1,arr2,arr3):
    result = []

    i = 0
    j = 0
    k = 0

    while i < len(arr1) or j < len(arr2) or k < len(arr3):

        if i < len(arr1):
            smallest = arr1[i]
            selected = 1
        else:
            smallest = float('inf')
            selected = 0

        if j < len(arr2) and arr2[j] < smallest:
            smallest = arr2[j]
            selected = 2

        if k < len(arr3) and arr3[k] < smallest:
            smallest = arr3[k]
            selected = 3

        if not result or result[-1] !=smallest:
            result.append(smallest)


        if selected == 1:
            i+=1
        elif selected == 2:
            j+=1
        elif selected == 3:
            k+=1
    return result



print(merge_three_sorted([1, 2, 3, 4, 5], [1, 2, 3, 6], [2, 3, 4, 7]))
# Expected: [1, 2, 3, 4, 5, 6, 7]

print(merge_three_sorted([1, 5, 10], [2, 5, 8], [3, 5, 9]))
# Expected: [1, 2, 3, 5, 8, 9, 10]

print(merge_three_sorted([1, 1, 1], [1, 1], [1, 1, 1]))
# Expected: [1]

print(merge_three_sorted([1, 3, 5], [2, 4, 6], [7, 8, 9]))
# Expected: [1, 2, 3, 4, 5, 6, 7, 8, 9]

print(merge_three_sorted([], [1, 2], [2, 3]))
# Expected: [1, 2, 3]

print(merge_three_sorted([], [], []))
Expected: []