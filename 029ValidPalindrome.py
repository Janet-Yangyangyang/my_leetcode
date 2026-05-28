"""
125. Valid Palindrome
A phrase is a palindrome if, after converting all uppercase letters into lowercase letters 
and removing all non-alphanumeric characters, it reads the same forward and backward. 
Alphanumeric characters include letters and numbers.
Given a string s, return true if it is a palindrome, or false otherwise.
Example 1: 
Input: s = "A man, a plan, a canal: Panama"
Output: true Explanation: "amanaplanacanalpanama" is a palindrome.
"""

"""
最优解法: Runtime:11ms,Beats:33.37%  Memory:19.46MB,Beats:94.36%
# isalnum()方法：如果字符串至少有一个字符，并且所有字符都是字母或数字，则返回True，否则返回False.
"""

class Solution:
    def isPalindrome(self, s: str) -> bool:
        l, r = 0, len(s) - 1
        while l < r:
            while l < r and not s[l].isalnum():
                l += 1
            while l < r and not s[r].isalnum():
                r -= 1
            if s[l].lower() != s[r].lower():
                return False
            l += 1
            r -= 1
        return True


# test cases
solution = Solution()
print(solution.isPalindrome("r0ce a car"))  # False
# print(solution.isPalindrome("A man, a plan, a canal: Panama"))  # True
# print(solution.isPalindrome("race a car"))  # False




"""
我的解法
ascii:48:0, 57:9, 65:A, 90:Z, 97:a, 122:z
Runtime:195ms,Beats:5.25%  Memory:23.34MB,Beats:13.09%
"""

# class Solution:
#     def isPalindrome(self, s: str) -> bool:
#         if not s:
#             return True
#         meta = "abcdefghijklmnopqrstuvwxyz0123456789"
#         META = meta.upper()
#         sNew = []
#         for i in s:
#             if ord(i) > 47 and ord(i) < 58:
#                 sNew.append(i)
#             if i in meta or i in META:
#                 sNew.append(i.lower())
#             i.isalnum
#         idx = 0
#         while sNew:
#             if sNew[idx] != sNew.pop():
#                 return False
#             if sNew:
#                 sNew.pop(idx)
#         return True

