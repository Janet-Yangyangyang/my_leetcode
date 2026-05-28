"""
把不等于val的数找出来放到ls中，然后清空nums,再把不等于val的数添加到nums中，最后返回不等于val的数的个数。
用时：O(n)，空间：O(n)，用clear,extend方法
不使用列表赋值的方法，不会增加新的地址空间，leetcode在原列表检查可以通过
"""
from typing import Any, List, Optional
# class Solution:
#     def removeElement(self, nums: List[int], val: int) -> int:
#         if val not in nums:
#             return len(nums)
#         ls = []
#         for i in nums:
#             if i != val:
#                 ls.append(i)
#         nums.clear()
#         nums.extend(ls)
#         return len(ls)


"""
The recommended solution is to use two pointers to overwrite the elements in the original list. The first pointer (i) iterates through the list, while the second pointer (k) keeps track of the position to overwrite. Whenever we encounter an element that is not equal to val, we overwrite the element at index k with the current element and increment k. Finally, we return k as the new length of the list without the val elements.
This approach has a time complexity of O(n) and a space complexity of O(1)
"""
class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        k = 0
        for i in range(len(nums)):
            if nums[i] != val:
                nums[k] = nums[i]
                k += 1
        return k
    

