
"""
Problem: Minimum Difference Between Two Sorted Arrays

Description:
You are given two integer arrays, arr1 and arr2, both sorted
in ascending order.

Find the minimum absolute difference between any element
from arr1 and any element from arr2.

Return the minimum difference as an integer.

Requirements:
1. Both input arrays are sorted in ascending order.
2. Select exactly one element from each array.
3. Calculate the absolute difference between the selected elements.
4. Return the smallest absolute difference found.
5. Handle negative numbers and duplicate elements.
6. If either array is empty, return -1.
7. Do not use set(), sort(), or sorted().
8. Solve the problem using the Two Pointers technique.

Example 1:
Input:
arr1 = [1, 3, 15, 20, 30]
arr2 = [2, 16, 19, 25]

Output:
1

Explanation:
The minimum difference is between 20 and 19.
abs(20 - 19) = 1

Example 2:
Input:
arr1 = [10, 20, 30]
arr2 = [5, 15, 25]

Output:
5

Example 3:
Input:
arr1 = [1, 5, 10]
arr2 = [1, 5, 10]

Output:
0

Function Signature:
def minimum_difference(arr1, arr2):
    pass

Expected Time Complexity:
O(n + m)

Expected Auxiliary Space Complexity:
O(1)
"""

def minimum_difference(arr1,arr2):
    i = 0
    j = 0

    minimum_difference = float('inf')

    while i < len(arr1) and j < len(arr2):

        minimum_difference = min(minimum_difference,abs(arr1[i] - arr2[j]))

        if arr1[i] < arr2[j]:
            i+=1
        elif arr2[j] < arr1[i]:
            j+=1
        else:

            minimum_difference = 0
            return minimum_difference

    return -1 if minimum_difference == float('inf') else minimum_difference

    



# Test Cases

print(minimum_difference([1,3,15,20,30], [2,16,19,25]))  # 1

print(minimum_difference([10,20,30], [5,15,25]))  # 5

print(minimum_difference([1,5,10], [1,5,10]))  # 0

print(minimum_difference([], [1,2,3]))  # -1

print(minimum_difference([1,2,3], []))  # -1

print(minimum_difference([-10,-5,0], [-8,-3,2]))  # 2

print(minimum_difference([1,2,3], [10,20,30]))  # 7

print(minimum_difference([5], [8]))  # 3

print(minimum_difference([1,1,1], [1,1,1]))  # 0

print(minimum_difference([1,4,7,10], [2,5,8,11]))  # 1
