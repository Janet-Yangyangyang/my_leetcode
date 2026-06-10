"""
217. Contains Duplicate
Given an integer array nums, 
return true if any value appears at least twice in the array, 
and return false if every element is distinct.
"""

# Runtime 18ms Beats 26.88%   Memory 31.18MB Beats 86.93%
from typing import List
class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        return len(set(nums)) != len(nums)