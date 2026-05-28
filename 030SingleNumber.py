"""
136. Single Number
Given a non-empty array of integers nums, every element appears twice except for one. Find that single one.
## 算法复杂度要求：
# You must implement a solution with a linear runtime complexity and use only constant extra space.
1. linear runtime complexity
时间复杂度必须是 O(n)
只能遍历一遍数组，不能双重循环、不能排序。
2. constant extra space
额外空间必须是 O(1)
不能用:set,dict,list
"""
# ^	按位异或运算符：当两对应的二进位相异时，结果为1: a ^ a = 0, a ^ 0 = a
from typing import List

class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        res = 0
        for i in nums:
            res ^= i
        return res
