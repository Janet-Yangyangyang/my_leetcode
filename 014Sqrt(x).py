# class Solution:
#     def mySqrt(self, x: int) -> int:
#         if x == 1:
#             return 1
#         tag = x//2
#         while tag**2 > x:
#             tag -=1
#         return tag
    
class Solution:
    def mySqrt(self, x: int) -> int:
        if x == 1 or x == 0:
            return x
        tag = x//2
        while tag**2 > x:
            temp = x//tag
            tag = (tag + temp) // 2
        return tag

# Test cases
solution = Solution()
print(solution.mySqrt(2147395599))   # 2
print(solution.mySqrt(0))   # 0
