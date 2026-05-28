"""
链表的解法，留着自己备份，原题要求是在原列表上修改，所以这个解法不满足要求，虽然也能AC。
"""
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
from typing import Any, List, Optional
class Solution:
    def removeDuplicates(self, nums) -> int:
        def listNodecreate(nums):
            dummy = ListNode()
            tail = dummy
            for i in nums:
                tail.next = ListNode(i)
                tail = tail.next
            return dummy.next
        def nodetolist(nodes):
            res = []
            while nodes:
                res.append(nodes.val)
                nodes = nodes.next
            return res
        
        nsnode = listNodecreate(nums)
        nodetail = nsnode
        while nodetail:
            while nodetail.next and nodetail.val == nodetail.next.val:
                nodetail.next = nodetail.next.next  
            nodetail = nodetail.next
        return len(nodetolist(nsnode))

print(Solution().removeDuplicates([0, 0, 1, 1, 1, 2, 2, 3, 3, 4]))  # Output: 5


"""
顺着写，从wridx=0开始，rd从1开始往后走，遇到不一样的就把rd的值写到wridx+1的位置上，
并把wridx往后挪一位。最后返回wridx+1就是不重复元素的个数了。
"""
# class Solution:
#     def removeDuplicates(self, nums) -> int:
#         if len(nums)<1:
#             return len(nums)
#         wridx = 0
#         for rd in range(1, len(nums)):
#             if nums[rd] != nums[wridx]:
#                 nums[wridx+1] = nums[rd]
#                 wridx += 1
#         return wridx+1 # return the 【length】 of the unique elements, which is the 【index + 1】
# # Test cases
# solution = Solution()
# print(solution.removeDuplicates([1, 1, 2]))  # Output: 2
# print(solution.removeDuplicates([0, 0, 1, 1, 1, 2, 2, 3, 3, 4]))  # Output: 5


# class Solution:
#     def removeDuplicates(self, nums: List[int]) -> int:
#         if not nums:
#             return 0
#         write_index = 1
#         for read_index in range(1, len(nums)):
#             if nums[read_index] != nums[read_index - 1]:
#                 nums[write_index] = nums[read_index]
#                 write_index += 1
        
#         return write_index
    
# # Test cases
# solution = Solution()
# print(solution.removeDuplicates([1, 1, 2]))  # Output: 2
# print(solution.removeDuplicates([0, 0, 1, 1, 1, 2, 2, 3, 3, 4]))  # Output: 5


# class Solution:
#     def removeDuplicates(self, nums) -> int:
#         if not nums:
#             return nums
#         numls = [nums[0]]
#         for n in nums[1:]:
#             if n == numls[-1]:
#                 continue
#             else:
#                 numls.append(n)
#         k = len(numls)
#         return k
    
# # Test cases
# solution = Solution()
# print(solution.removeDuplicates([1, 1, 2]))  # Output: 2
# print(solution.removeDuplicates([0, 0, 1, 1, 1, 2, 2, 3, 3, 4]))  # Output: 5