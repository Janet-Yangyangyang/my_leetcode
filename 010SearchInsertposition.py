"""
Be careful with the idx during processing, 
left should be updated to mid + 1 and right should be updated to mid - 1
"""
from typing import Any, List, Optional
class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        left, right = 0, len(nums) - 1
        while left <= right:
            mid = left + (right - left) // 2
            
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        
        return left
    
solution = Solution().searchInsert([1,3,4,6,8,9], 7)
print(solution)