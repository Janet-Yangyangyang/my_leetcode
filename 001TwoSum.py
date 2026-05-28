"""
Given an array of integers nums and an integer target, 
return indices of the two numbers such that they add up to target.
each input would have exactly one solution, may not use the same element twice.
You can return the answer in any order.
Example 1:
Input: nums = [2,7,11,15], target = 9           Output: [0,1]
Example 2:
Input: nums = [3,2,4], target = 6               Output: [1,2]
Example 3:
Input: nums = [3,3], target = 6                 Output: [0,1]
"""

from typing import Any, List, Optional
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        tempdic = {}
        for i,j in enumerate(nums):
            supplem = target-nums[i]
            if supplem in tempdic:
                return [i, tempdic[supplem]]
            tempdic[j] = i

# Test cases
solution = Solution()
print(solution.twoSum([2,7,11,15], 9))  # [0, 1]
print(solution.twoSum([3,2,4], 6))       # [1, 2]
print(solution.twoSum([3,3], 6))         # [0, 1]   


"""
================================
我的解法：
================================
"""
# class Solution:
#     def twoSum(self, nums: List[int], target: int) -> List[int]:
        # for i in nums:
        #     j = target - i
        #     if j == i:
        #         # 关键：解决重复的问题，如果j和i相等，需要找到两个相同的数，所以检查nums中是否有两个i。
        #         indices = [i for i, x in enumerate(nums) if x == j]
        #         if len(indices) > 1:
        #             return indices
        #         else:
        #             continue
        #     else:
        #         if j in nums:
        #             return [nums.index(i), nums.index(j)]
                    
# # Test cases
# solution = Solution()
# print(solution.twoSum([2,7,11,15], 9))  # [0, 1]
# print(solution.twoSum([3,2,4], 6))       # [1, 2]
# print(solution.twoSum([3,3], 6))         # [0, 1]   