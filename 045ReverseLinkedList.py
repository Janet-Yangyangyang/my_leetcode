"""
206. Reverse Linked List 
Given the head of a singly linked list, 
reverse the list, and return the reversed list.
"""

from typing import Optional
from utils.ListNodeModel import ListNode, create_linked_list


# Runtime 0ms Beats 100.00%  Memory 20.50MB Beats 65.62%
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        node = head
        while node:
            pstnode = node.next
            node.next = prev
            prev = node
            node = pstnode
        return prev
    

# Runtime 0ms Beats 100.00%   Memory 20.73MB Beats 7.59%
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head or not head.next:
            return head
        newhead = self.reverseList(head.next)
        head.next.next = head
        head.next = None
        return newhead