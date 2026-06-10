"""
219. Contains Duplicate II
Given an integer array nums and an integer k, return true 
if there are two distinct indices i and j in the array 
such that nums[i] == nums[j] and abs(i - j) <= k.
"""

# Runtime 80ms Beats 6.61%  Memory 36.62MB Beats 29.64%
class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        dic = {}
        for i, j in enumerate(nums):
            if j in dic:
                if abs(i - dic[j]) <= k:
                    return True
            dic[j] = i
        return False


# Runtime 31ms Beats 67.51%  Memory 36.79MB Beats 17.51%
# 这里思考不够果断，就是在算最近一次出现的index 和当前这个index的差值，之前出现过的都可以放弃比较
from typing import List
class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        dic = {}
        dups = []
        for i, j in enumerate(nums):
            if j not in dic:
                dic[j] = i
            else:
                dups.append(dic[j])
                dic[j] = i
                for d in dups:
                    if abs(i - d) <=k:
                        return True
        return False