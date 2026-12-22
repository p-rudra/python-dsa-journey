# Question 16: Valid Palindrome II
#
# Given a string s, return True if the string can become a palindrome
# after deleting at most one character.
#
# You can delete zero or one character.
#
# Requirements:
# 1. Use the two-pointer technique.
# 2. Do not use slicing [::-1].
# 3. Do not use reversed().
# 4. Try to solve it in O(n) time.
#
# Example 1:
# s = "aba"
# Output: True
# Explanation: It is already a palindrome.
#
# Example 2:
# s = "abca"
# Output: True
# Explanation: Delete either 'b' or 'c'.
#
# Example 3:
# s = "abc"
# Output: False
# Explanation: One deletion cannot make it a palindrome.
#
# Example 4:
# s = "deeee"
# Output: True

def check_palindrome(left,right,s):

    while left < right:
        if s[left] != s[right]:
            return False

        left+=1
        right-=1

    return True



def valid_palindrome_ii(s):

    left = 0
    right = len(s) - 1

    while left < right:
        if s[left] == s[right]:
            left+=1
            right-=1
        else:
            return check_palindrome(left+1,right,s) or check_palindrome(left,right-1,s)

    return True

print(valid_palindrome_ii("aba"))       # True
print(valid_palindrome_ii("abca"))      # True
print(valid_palindrome_ii("abc"))       # False
print(valid_palindrome_ii("deeee"))     # True
print(valid_palindrome_ii("racecar"))   # True
print(valid_palindrome_ii("ab"))        # True
print(valid_palindrome_ii("abcdef"))    # False
print(valid_palindrome_ii("a"))         # True
print(valid_palindrome_ii(""))          # True
print(valid_palindrome_ii("aaaa"))      # True
print(valid_palindrome_ii("aab"))       # True
print(valid_palindrome_ii("aabb"))      # False
print(valid_palindrome_ii("abccbxa"))   # True