# Question 17: Backspace String Compare
#
# Given two strings s and t, return True if they are equal
# after processing all backspace characters.
#
# The character '#' represents a backspace.
# A backspace removes the previous character if one exists.
# If there is no previous character, the backspace does nothing.
#
# Requirements:
# 1. Try to use the two-pointer technique.
# 2. Do not use slicing to reverse the strings.
# 3. Try to solve it in O(n + m) time.
#
# Example 1:
# s = "ab#c"
# t = "ad#c"
# Output: True
# Explanation: Both become "ac".
#
# Example 2:
# s = "ab##"
# t = "c#d#"
# Output: True
# Explanation: Both become empty strings.
#
# Example 3:
# s = "a#c"
# t = "b"
# Output: False
#
# Example 4:
# s = "a##c"
# t = "#a#c"
# Output: True


def next_valid_char(s,index):
    skip = 0

    while index >= 0 :
        if s[index] == "#":
            skip+=1
        elif skip > 0:
            skip-=1
        else:
            return index

        index-=1

    return -1 
        

def backspace_compare(s,t):

    p1 = len(s) - 1
    p2 = len(t) - 1

    while p1 >=0 and p2 >= 0:
        p1 = next_valid_char(s,p1)
        p2 = next_valid_char(t,p2)

        if p1 == -1 and p2 == -1:
            return True

        if p1 == -1 or p2 == -1:
            return False

        if s[p1] != t[p2]:
            return False

        p1 -= 1
        p2 -= 1

    return True



print(backspace_compare("ab#c", "ad#c"))       # True
print(backspace_compare("ab##", "c#d#"))       # True
print(backspace_compare("a#c", "b"))           # False
print(backspace_compare("a##c", "#a#c"))       # True
print(backspace_compare("abc", "abc"))         # True
print(backspace_compare("abc#", "ab"))         # True
print(backspace_compare("###", ""))            # True
print(backspace_compare("a###", ""))           # True
print(backspace_compare("a#b#c#", ""))         # True
print(backspace_compare("xywrrmp", "xywrrmu#p")) # True
print(backspace_compare("bxj##tw", "bxo#j##tw")) # True
print(backspace_compare("nzp#o#g", "b#nzp#o#g")) # True
print(backspace_compare("a#b", "b"))           # True