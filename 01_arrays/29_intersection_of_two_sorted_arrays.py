
"""
Problem: Intersection of Two Sorted Arrays

Description:
You are given two integer arrays, arr1 and arr2, both sorted
in ascending order.

Find all unique elements that are present in both arrays
and return them in a new array.

Requirements:
1. Both input arrays are sorted in ascending order.
2. An element must be present in both arrays to be included.
3. Each common element should appear only once in the output.
4. The output must be sorted in ascending order.
5. Handle empty arrays.
6. Do not use set(), sort(), or sorted().
7. Solve the problem using the Two Pointers technique.

Example 1:
Input:
arr1 = [1, 2, 2, 3, 4, 5]
arr2 = [2, 2, 3, 5, 6]

Output:
[2, 3, 5]

Example 2:
Input:
arr1 = [1, 3, 5, 7, 9]
arr2 = [2, 4, 6, 8, 10]

Output:
[]

Example 3:
Input:
arr1 = [1, 2, 3, 4, 5]
arr2 = [1, 2, 3, 4, 5]

Output:
[1, 2, 3, 4, 5]

Function Signature:
def intersection(arr1, arr2):
    pass

Expected Time Complexity:
O(n + m)

Expected Auxiliary Space Complexity:
O(1), excluding the output array.
"""



def intersection(arr1,arr2):

    i = 0
    j = 0

    result = []


    while i < len(arr1) and j < len(arr2):

        if arr1[i] < arr2[j]:
            i+=1
        elif arr2[j] < arr1[i]:
            j+=1
        else:

            if not result or result[-1]!=arr1[i]:
                result.append(arr1[i])

            i+=1
            j+=1

    return result



# Test Cases

print(intersection([1,2,2,3,4,5], [2,2,3,5,6]))  # [2,3,5]

print(intersection([], [1,2,3]))  # []

print(intersection([1,2,3], []))  # []

print(intersection([1,3,5], [2,4,6]))  # []

print(intersection([1,2,3,4], [1,2,3,4]))  # [1,2,3,4]

print(intersection([-5,-3,0,2], [-3,0,2,5]))  # [-3,0,2]

print(intersection([1,1,1,2,2], [1,1,2,2,2]))  # [1,2]

print(intersection([10], [10]))  # [10]

print(intersection([1,2,3,4,5], [5,6,7,8,9]))  # [5]

print(intersection([1,2,3], [4,5,6]))  # []
