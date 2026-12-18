# Question 14: Is Subsequence
#
# Given two strings s and t, determine whether s is a subsequence of t.
#
# A subsequence is formed by deleting zero or more characters
# from a string without changing the order of the remaining characters.
#
# Requirements:
# 1. Use the two-pointer technique.
# 2. Do not use slicing or built-in subsequence shortcuts.
# 3. Try to solve it in O(n) time, where n is the length of t.
#
# Example 1:
# s = "abc"
# t = "ahbgdc"
# Output: True
#
# Example 2:
# s = "axc"
# t = "ahbgdc"
# Output: False
#
# Example 3:
# s = ""
# t = "ahbgdc"
# Output: True
#
# Example 4:
# s = "abc"
# t = "abc"
# Output: True

def is_sub_sequence(s, t):

    if len(s) > len(t):
        return False

    s_pointer = 0
    t_pointer = 0

    while s_pointer < len(s) and t_pointer < len(t):

        if s[s_pointer] == t[t_pointer]:
            s_pointer += 1

        t_pointer += 1

    return s_pointer == len(s)

print(is_sub_sequence("aaa","aaaa"))