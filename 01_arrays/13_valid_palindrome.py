# Question 13: Valid Palindrome
#
# Given a string s, determine whether it is a palindrome.
#
# Rules:
# 1. Ignore spaces and special characters.
# 2. Ignore uppercase/lowercase differences.
# 3. Consider only alphanumeric characters.
# 4. Return True if it is a palindrome, otherwise False.
#
# Requirements:
# 1. Use the two-pointer technique.
# 2. Do not use slicing [::-1].
# 3. Do not use reversed().
# 4. Try to solve it in O(n) time.
#
# Example 1:
# s = "A man, a plan, a canal: Panama"
# Output: True
#
# Example 2:
# s = "race a car"
# Output: False
#
# Example 3:
# s = " "
# Output: True


s = " "

def valid_palindrome(s):

    left = 0
    right = len(s) - 1

    while left < right :

        while left < right and not s[left].isalnum():
            left+=1

        while left<right and not s[right].isalnum():
            right-=1

        if s[left].lower()!=s[right].lower():
            return False
        
        left+=1
        right-=1
       

    return True

print(valid_palindrome("A man, a plan, a canal: Panama"))  # True
print(valid_palindrome("race a car"))                      # False
print(valid_palindrome(" "))                               # True
print(valid_palindrome("0P"))                              # False
print(valid_palindrome("a1b1a"))                            # True
print(valid_palindrome("., "))                              # True
print(valid_palindrome("Madam"))                            # True
print(valid_palindrome("12321"))                            # True

