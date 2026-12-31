
"""
Problem: Find Common Elements in Three Sorted Arrays

Description:
You are given three integer arrays, each sorted in ascending order.

Find all elements that are present in all three arrays and
return them in a new array.

Requirements:
1. All three input arrays are sorted in ascending order.
2. An element must be present in all three arrays to be included.
3. The output must be sorted in ascending order.
4. Each common element should appear only once in the output,
   even if it appears multiple times in the input arrays.
5. Handle empty arrays.
6. Do not use set(), sort(), or sorted().
7. Try to solve the problem using three pointers.

Example 1:
Input:
arr1 = [1, 5, 10, 20, 40, 80]
arr2 = [6, 7, 20, 80, 100]
arr3 = [3, 4, 15, 20, 30, 70, 80, 120]

Output:
[20, 80]

Example 2:
Input:
arr1 = [1, 2, 3, 4, 5]
arr2 = [2, 3, 4, 5, 6]
arr3 = [3, 4, 5, 7, 8]

Output:
[3, 4, 5]

Example 3:
Input:
arr1 = [1, 2, 3]
arr2 = [4, 5, 6]
arr3 = [7, 8, 9]

Output:
[]

Example 4:
Input:
arr1 = [1, 2, 2, 3, 4]
arr2 = [2, 2, 3, 4, 5]
arr3 = [2, 3, 3, 4, 6]

Output:
[2, 3, 4]

Example 5:
Input:
arr1 = []
arr2 = [1, 2, 3]
arr3 = [1, 2, 3]

Output:
[]

Function Signature:
def common_elements(arr1, arr2, arr3):
    pass

Expected Time Complexity:
O(n + m + p)

Expected Auxiliary Space Complexity:
O(1), excluding the output array.
"""


def common_elements(arr1, arr2, arr3):
    i = 0
    j = 0
    k = 0

    result = []

    while i < len(arr1) and j < len(arr2) and k < len(arr3):

        if arr1[i] == arr2[j] == arr3[k]:

            if not result or result[-1] != arr1[i]:
                result.append(arr1[i])

            i += 1
            j += 1
            k += 1

            continue

        smallest = min(arr1[i], arr2[j], arr3[k])

        if arr1[i] == smallest:
            i += 1

        if arr2[j] == smallest:
            j += 1

        if arr3[k] == smallest:
            k += 1

    return result



        


# Test Cases

print(common_elements([1,5,10,20,40,80], [6,7,20,80,100], [3,4,15,20,30,70,80,120]))  # [20, 80]

print(common_elements([1,2,3,4,5], [2,3,4,5,6], [3,4,5,7,8]))  # [3, 4, 5]

print(common_elements([1,2,3], [4,5,6], [7,8,9]))  # []

print(common_elements([1,2,2,3,4], [2,2,3,4,5], [2,3,3,4,6]))  # [2, 3, 4]

print(common_elements([], [1,2,3], [1,2,3]))  # []

print(common_elements([-5,-3,0,2], [-5,-3,1,2], [-5,-3,2,4]))  # [-5, -3, 2]

print(common_elements([1], [1], [1]))  # [1]

print(common_elements([1,2,3], [1,2,3], [1,2,3]))  # [1, 2, 3]

print(common_elements([1,2,3], [], []))  # []

print(common_elements([1,1,1,2,2], [1,1,2,2,3], [1,2,2,2,4]))  # [1, 2]
