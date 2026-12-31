
"""
Problem: Minimum Difference Between Any Two Elements

Description:
Given a sorted integer array nums, find the minimum
absolute difference between any two distinct elements.

Return the minimum difference.

Requirements:
1. The array is sorted in ascending order.
2. Select two elements at different indices.
3. Handle negative numbers and duplicates.
4. If fewer than two elements exist, return -1.
5. Do not use sort(), sorted(), or set().
6. Solve using the Two Pointers technique.

Example 1:
Input: [1, 3, 4, 8, 10]
Output: 1

Explanation:
abs(4 - 3) = 1

Example 2:
Input: [2, 5, 9, 12]
Output: 3

Explanation:
abs(5 - 2) = 3

Function Signature:
def minimum_pair_difference(nums):
    pass

Expected Time Complexity: O(n)
Expected Auxiliary Space Complexity: O(1)
"""


def minimum_pair_difference(arr):


    minimum_difference = float('inf')

    if len(arr) < 2:
        return -1

    for i in range(1,len(arr)):

        minimum_difference = min(minimum_difference,abs(arr[i-1] - arr[i]))

    return -1 if minimum_difference == float('inf') else minimum_difference








# Test Cases

print(minimum_pair_difference([1, 3, 4, 8, 10]))  # 1
print(minimum_pair_difference([2, 5, 9, 12]))     # 3
print(minimum_pair_difference([1, 1, 5, 8]))      # 0
print(minimum_pair_difference([-5, -2, 0, 4]))    # 2
print(minimum_pair_difference([10, 20]))          # 10
print(minimum_pair_difference([5]))               # -1
print(minimum_pair_difference([]))                # -1
print(minimum_pair_difference([1, 2, 3, 4, 5]))   # 1
print(minimum_pair_difference([-10, -8, -5]))     # 2
print(minimum_pair_difference([7, 7]))            # 0
