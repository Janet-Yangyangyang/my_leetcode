"""
203. Remove Linked List Elements
Given the head of a linked list and an integer val, remove all the nodes of the linked list that has Node.val == val, and return the new head.
Example 1:
Input: head = [1,2,6,3,4,5,6], val = 6    Output: [1,2,3,4,5]
"""

# Runtime 0ms Beats 100.00%   Memory 22.18MB Beats 99.02%


from utils.ListNodeModel import ListNode, create_linked_list
from typing import Optional,int,List
class Solution:
    def removeElements(self, head:Optional[ListNode], val:int)->Optional[ListNode]:
        nodehd = ListNode(0)
        nodehd.next = head
        tail = nodehd
        while tail and tail.next:
            if tail.next.val == val:
                tail.next = tail.next.next
            else:
                tail = tail.next
        return nodehd.next