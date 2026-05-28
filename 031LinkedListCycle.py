"""
141. Linked List Cycle
Given head, the head of a linked list, determine if the linked list has a cycle in it.
There is a cycle in a linked list if there is some node in the list that can be reached again 
by continuously following the next pointer. 
Internally, pos is used to denote the index of the node that tail's next pointer is connected to.
Note that pos is not passed as a parameter.
Return true if there is a cycle in the linked list. Otherwise, return false.
"""


# stardard solution-Floyd判圈算法/龟兔赛跑算法: 
# 用不同速度的指针，判断是否存在循环结构,找环的入口（142）| 判断 happy number | 数组循环检测
# Runtime 58ms  Beats 29.12% Memory 22.52MB  Beats 54.08%

from collections import deque
from typing import Optional
from utils.ListNodeModel import ListNode, create_linked_list
class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                return True
        return False


# my solution:Runtime
# 1159ms Beats 6.38%  Memory 22.78 MB   Beats 14.16%
# class Solution:
#     def hasCycle(self, head: Optional[ListNode]) -> bool:
#         if not head:
#             return False
#         que = deque([head])
#         node = head.next
#         while node:
#             if node in que:
#                 return True
#             que.append(node)
#             node = node.next
#         return False
