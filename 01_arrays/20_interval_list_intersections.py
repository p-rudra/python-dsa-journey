# Question 20: Interval List Intersections
#
# Given two lists of closed intervals, firstList and secondList,
# return their intersection.
#
# Each interval is represented as [start, end].
#
# Both lists are:
# 1. Sorted in ascending order.
# 2. Non-overlapping within their own list.
#
# Two intervals overlap when:
# max(start1, start2) <= min(end1, end2)
#
# Requirements:
# 1. Use the two-pointer technique.
# 2. Do not use nested loops.
# 3. Aim for O(n + m) time complexity.
#
# Example:
# firstList = [[0, 2], [5, 10], [13, 23], [24, 25]]
# secondList = [[1, 5], [8, 12], [15, 24], [25, 26]]
#
# Output:
# [[1, 2], [5, 5], [8, 10], [15, 23], [24, 24], [25, 25]]


def interval_intersection(first_list,second_list):
    i = 0
    j = 0

    result = []

    while i < len(first_list) and j < len(second_list):
        start1 = first_list[i][0]
        start2 = second_list[j][0]
        end1 = first_list[i][1]
        end2 = second_list[j][1]

        interval_start = max(start1,start2)
        interval_end = min(end1,end2)

        if interval_start <= interval_end:
            result.append([interval_start,interval_end])

        if first_list[i][1] <second_list[j][1]:
            i+=1
        else:
            j+=1

    return result


print(interval_intersection([[1, 3]], [[2, 4]]))
# [[2, 3]]

print(interval_intersection([[1, 5]], [[5, 8]]))
# [[5, 5]]

print(interval_intersection([[1, 2], [5, 10]], [[3, 4]]))
# []

print(interval_intersection([[1, 10]], [[2, 3], [4, 5], [6, 7]]))
# [[2, 3], [4, 5], [6, 7]]

print(interval_intersection([], [[1, 3]]))
# []

print(interval_intersection([[1, 2], [5, 6]], [[1, 2], [5, 6]]))
# [[1, 2], [5, 6]]

print(interval_intersection([[1, 4], [7, 10]], [[2, 3], [8, 12]]))
# [[2, 3], [8, 10]]