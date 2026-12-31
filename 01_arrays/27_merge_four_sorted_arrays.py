
"""
Problem: Merge Four Sorted Arrays

Description:
You are given four integer arrays, each sorted in ascending order.

Merge all four arrays into a single array that is also sorted
in ascending order.

The resulting array must contain only unique elements.
If an element appears multiple times across the input arrays,
it should appear only once in the output.

Requirements:
1. All input arrays are sorted in ascending order.
2. The input arrays can be empty.
3. The output must be sorted in ascending order.
4. Duplicate elements must be removed.
5. Do not use set(), sort(), or sorted().
6. Try to solve the problem using multiple pointers.

Example 1:
Input:
arr1 = [1, 4, 7]
arr2 = [2, 4, 8]
arr3 = [3, 6, 9]
arr4 = [1, 5, 7]

Output:
[1, 2, 3, 4, 5, 6, 7, 8, 9]

Example 2:
Input:
arr1 = [1, 2, 3]
arr2 = []
arr3 = [2, 3, 4]
arr4 = [3, 5, 6]

Output:
[1, 2, 3, 4, 5, 6]

Example 3:
Input:
arr1 = []
arr2 = []
arr3 = []
arr4 = []

Output:
[]

Expected Time Complexity: O(n + m + p + q)
Expected Space Complexity: O(n + m + p + q) for the output array.

Function Signature:
def merge_four_sorted_arrays(arr1, arr2, arr3, arr4):
    pass
"""

def merge_four_sorted_arrays(arr1,arr2,arr3,arr4):
    i = 0
    j = 0
    k = 0
    l = 0

    result = []

    while i < len(arr1) or j < len(arr2) or k < len(arr3) or l < len(arr4):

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

        if l < len(arr4) and arr4[l] < smallest:
            smallest = arr4[l]
            selected = 4

        if not result or result[-1]!=smallest:
            result.append(smallest)

        
        if selected == 1:
            i+=1
        elif selected == 2:
            j+=1
        elif selected == 3:
            k+=1
        elif selected == 4:
            l+=1

    return result



print(merge_four_sorted_arrays([1,5,9], [2,6,10], [3,7,11], [4,8,12]))  # [1,2,3,4,5,6,7,8,9,10,11,12]
print(merge_four_sorted_arrays([1,2,3], [1,2,3], [1,2,3], [1,2,3]))  # [1,2,3]
print(merge_four_sorted_arrays([], [2,4,6], [], [1,3,5]))  # [1,2,3,4,5,6]
print(merge_four_sorted_arrays([], [], [], []))  # []
print(merge_four_sorted_arrays([-10,-5,0], [-8,-5,2], [-7,-3,4], [-9,-1,5]))  # [-10,-9,-8,-7,-5,-3,-1,0,2,4,5]
print(merge_four_sorted_arrays([1,1,1,2,2], [1,1,2,2,3], [1,2,2,3,3], [2,2,3,3,4]))  # [1,2,3,4]
print(merge_four_sorted_arrays([1,2,3,4,5], [], [], []))  # [1,2,3,4,5]
print(merge_four_sorted_arrays([1], [2,3,4,5,6], [0,7], [3,8,9]))  # [0,1,2,3,4,5,6,7,8,9]
print(merge_four_sorted_arrays([1,4,7], [1,4,8], [1,4,9], [1,4,10]))  # [1,4,7,8,9,10]
print(merge_four_sorted_arrays([5], [2], [5], [1]))  # [1,2,5]