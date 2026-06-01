"""
202. Happy Number
Write an algorithm to determine if a number n is happy.
A happy number is a number defined by the following process:
Starting with any positive integer, 
replace the number by the sum of the squares of its digits.
Repeat the process until the number equals 1 (where it will stay), 
or it loops endlessly in a cycle which does not include 1.
Those numbers for which this process ends in 1 are happy.
Return true if n is a happy number, and false if not.
Example 1:

Input: n = 19
Output: true
Explanation:
12 + 92 = 82
82 + 22 = 68
62 + 82 = 100
12 + 02 + 02 = 1
Example 2:

Input: n = 2
Output: false
"""


# Runtime 0ms Beats 100.00%  Memory 19.37MB Beats 22.70%
class Solution:
    def isHappy(self, n: int) -> bool:
        """
        ===================
        total number in set, if duplicated, and there is no 1, stop and return False
        ===================
        """
        def calTtl(n):
            total = 0
            while n:
                digit = n % 10
                total += digit**2
                n //= 10
            return total

        ttlSet = set()
        while n != 1:
            if n in ttlSet:
                return False
            ttlSet.add(n)
            n = calTtl(n)
        return True


# Floyd's Tortoise and Hare algorithm
# Runtime 0ms Beats 100.00%  Memory 19.34MB Beats 22.70%
class Solution:
    def isHappy(self, n: int) -> bool:
        """
        ===================
        Floyd, fast slow circle
        ===================
        """
        def ttl_cal(n):
            ttl = 0
            while n:
                digit = n % 10
                n //= 10
                ttl += digit**2
            return ttl
        
        slw = n
        fst = ttl_cal(n)
        while fst != 1 and slw != fst:
            slw = ttl_cal(slw)
            fst = ttl_cal(ttl_cal(fst))
        
        return fst == 1