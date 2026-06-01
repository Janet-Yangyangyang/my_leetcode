
"""
leetcode191. Number of 1 Bits 
Given a positive integer n, 
write a function that returns the number of set bits in its binary representation 
(also known as the Hamming weight).
"""
# last bit removal solution
# Runtime 0ms Beats 100.00%   Memory 19.44MB Beats 21.92%
class Solution:
    def hammingWeight(self, n: int) -> int:
        res = 0
        while n:
            n &= n-1
            res += 1
        return res
    

# bit manipulation solution
# Runtime 0ms Beats 100.00%   Memory 19.13MB Beats 86.39%
class Solution:
    def hammingWeight(self, n: int) -> int:
        res = 0
        while n:
            res += n&1
            n >>= 1
        return res


# string int count solution
# Runtime 0ms Beats 100.00%  Memory 19.25MB Beats 55.19%
class Solution:
    def hammingWeight(self, n: int) -> int:
        nb = format(n,"b")
        res=0
        for b in nb:
            res+=int(b)
        return res
    

# Runtime 4ms Beats 4.20%   Memory 19.37MB Beats 21.92%
class Solution:
    def hammingWeight(self, n: int) -> int:
        res = 0
        while n >0:
            if n % 2 ==1:
                res += 1
            n //=2
        return res
    




