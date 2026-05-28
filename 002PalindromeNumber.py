"""
Palindrome Number:回文数字
正着看和倒着看都是一样的数字。负数不是回文数字，因为负号不对称。
最后一位是0的数字也不是回文数字，除非这个数字是0本身。
"""
# standard solution
from typing import Any, List, Optional
class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0 or (x % 10 == 0 and x != 0):
            return False
        reversed_half = 0
        while x > reversed_half:
            reversed_half = reversed_half * 10 + x % 10
            x //= 10
        return x == reversed_half or x == reversed_half // 10
    
# Test cases
solution = Solution()
print(solution.isPalindrome(22022))   # True
print(solution.isPalindrome(0))   # True
print(solution.isPalindrome(1001))   # True
print(solution.isPalindrome(133))   # False
print(solution.isPalindrome(121))  # True
print(solution.isPalindrome(-121)) # False
print(solution.isPalindrome(10))   # False
print(solution.isPalindrome(11))   # True



"""
================================
下面是之前的方案(自己写的)，效率较低
================================
"""
# class Solution:
#     def isPalindrome(self, x: int) -> bool: 
#         xs = list(str(x))
#         mid= len(xs) % 2
#         midindx = len(xs) // 2
#         if len(set(xs))==1:
#             return True
#         else:
#             indx = 0
#             while indx <= midindx:
#                 if xs[indx] == xs[len(xs)-1-indx]:
#                     indx += 1
#                 else:
#                     return False
#                     break
#             return True
        
# # Test cases
# solution = Solution()
# print(solution.isPalindrome(1001))   # True
# print(solution.isPalindrome(133))   # False
# print(solution.isPalindrome(121))  # True
# print(solution.isPalindrome(-121)) # False
# print(solution.isPalindrome(10))   # False
# print(solution.isPalindrome(11))   # True
