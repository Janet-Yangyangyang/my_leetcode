"""
real code
"""
# # Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
# class Solution:
#     # def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
#         # head is a 'ListNode' object, is not iterable，
#         # dont creat new listnode,just edit the origin one
#         hdtail = head
#         while hdtail and hdtail.next:
#             if hdtail.next.val == hdtail.val:
#                 hdtail.next = hdtail.next.next
#             else:
#                 hdtail = hdtail.next
#         return head
    






"""
以列表形式输入输出只是方便debug，实际提交时输入输出是链表形式的，题目要求不能创建新的链表节点，
只能修改原链表，所以在代码里创建了一个ListNode类和一个listNodecreate函数
来把输入的列表转换成链表形式，然后在deleteDuplicates函数里对链表进行去重操作，
最后再把去重后的链表转换回列表形式输出。
"""
from utils.ListNodeModel import listNodecreate
# class Solution:
#     def deleteDuplicates(self, head, headls:list[int]) -> list[int]:
#         # head is a 'ListNode' object, is not iterable，dont creat new listnode,just edit the origin one
#         head = listNodecreate([1, 1, 2])        
#         hdtail = head
#         while hdtail and hdtail.next:
#             if hdtail.next.val == hdtail.val:
#                 hdtail.next = hdtail.next.next
#             else:
#                 hdtail = hdtail.next
#         ls = []
#         while head:
#             ls.append(head.val)
#             head = head.next
        
#         return ls

# # Test cases
# solution = Solution()
# print(solution.deleteDuplicates([1, 1, 1]))  # Output: [1]
# print(solution.deleteDuplicates([1, 1, 2, 3, 3]))  # Output: [1, 2, 3]
# print(solution.deleteDuplicates([1, 1, 2]))  # Output: [1, 2]
