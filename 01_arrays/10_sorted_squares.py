# Question 10: Squares of a Sorted Array
#
# Given an integer array sorted in ascending order,
# return a new array containing the squares of every
# element, also sorted in ascending order.
#
# Requirements:
# 1. Use the two-pointer technique.
# 2. Do not use sorted() or sort().
# 3. Handle both negative and positive numbers.
# 4. Return a new array; do not modify the original.
#
# Example 1:
# arr = [-7, -3, 2, 3, 11]
# Output: [4, 9, 9, 49, 121]
#
# Example 2:
# arr = [-5, -2, 0, 1, 4]
# Output: [0, 1, 4, 16, 25]
#
# Example 3:
# arr = [1, 2, 3, 4]
# Output: [1, 4, 9, 16]

arr = [1, 2, 3, 4]

def sorted_squares(arr):
    result = [0]*len(arr)

    left = 0
    right = len(arr) - 1
    count = 0

    while left <= right:
        count+=1

        if abs(arr[right]) >= abs(arr[left]):
            result[len(arr)-count] = pow(arr[right],2)
            right-=1
        else:
            result[len(arr)-count] = pow(arr[left],2)
            left+=1


    return result


# 1. Only positive numbers
print(sorted_squares([1, 2, 3, 4]))
# Expected: [1, 4, 9, 16]


# 2. Only negative numbers
print(sorted_squares([-5, -4, -3, -1]))
# Expected: [1, 9, 16, 25]


# 3. Negative and positive numbers
print(sorted_squares([-7, -3, 2, 3, 11]))
# Expected: [4, 9, 9, 49, 121]


# 4. Array containing zero
print(sorted_squares([-5, -2, 0, 1, 4]))
# Expected: [0, 1, 4, 16, 25]


# 5. All elements are zero
print(sorted_squares([0, 0, 0, 0]))
# Expected: [0, 0, 0, 0]


# 6. Duplicate elements
print(sorted_squares([-3, -3, 2, 2]))
# Expected: [4, 4, 9, 9]


# 7. Single element
print(sorted_squares([-8]))
# Expected: [64]


# 8. Empty array
print(sorted_squares([]))
# Expected: []


# 9. Large negative and positive values
print(sorted_squares([-1000, -10, 5, 100]))
# Expected: [25, 100, 10000, 1000000]


# 10. Same absolute values on both sides
print(sorted_squares([-5, 0, 5]))
# Expected: [0, 25, 25]

