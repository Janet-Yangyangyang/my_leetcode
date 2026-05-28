"""
You are climbing a staircase. It takes n steps to reach the top.
Each time you can either climb 1 or 2 steps. In how many distinct ways can you climb to the top?
求解的最终方案：斐波那契数列，为什么？
因为每次只能爬1或2步，所以到达第n阶的方法数等于到达第n-1阶的方法数加上到达第n-2阶的方法数，
即f(n) = f(n-1) + f(n-2)，这就是斐波那契数列的定义。
为什么从3开始循环？
因为f(1) = 1和f(2) = 2已经是已知的基础情况了，所以从3开始计算f(n)。
"""
class Solution:
    def climbStairs(self, n: int) -> int:
        if n == 1:
            return 1
        elif n == 2:
            return 2
        else:
            step1 = 1
            step2 = 2
            for i in range(3, n+1):
                temp = step2
                step2 = step1 + step2
                step1 = temp
            return step2

# Test cases
solution = Solution()
print(solution.climbStairs(7))  # 2
print(solution.climbStairs(1))  # 1