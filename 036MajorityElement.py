"""
169. Majority Element
Given an array nums of size n, return the majority element.
The majority element is the element that appears more than ⌊n / 2⌋ times. 
You may assume that the majority element always exists in the array.
"""

from typing import List
# Runtime 7ms Beats 58.13% Memory 21.28MB Beats 20.35%
class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        cnt = 0
        candidate = None
        for i in nums:
            if cnt == 0:
                candidate = i
            if i == candidate:
                cnt += 1
            else:
                cnt -= 1
        return candidate