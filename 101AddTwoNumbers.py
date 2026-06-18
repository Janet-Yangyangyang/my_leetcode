"""
2. Add Two Numbers
You are given two non-empty linked lists representing two non-negative integers. 
The digits are stored in reverse order, and each of their nodes contains a single digit. 
Add the two numbers and return the sum as a linked list.
You may assume the two numbers do not contain any leading zero, except the number 0 itself.

Example 1:
Input: l1 = [2,4,3], l2 = [5,6,4]
Output: [7,0,8]
"""


from typing import Optional
from utils.ListNodeModel import ListNode

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# Carry solution, straightly cal each node and carry the extra to next node, 
# until both list and carry are empty
# Runtime 2ms Beats 70.68%  Memory 19.20MB Beats 96.01%

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0)
        cur = dummy
        carry = 0
        while l1 or l2 or carry:
            v1 = l1.val if l1 else 0
            v2 = l2.val if l2 else 0
            val = (v1 + v2 + carry) % 10
            cur.next = ListNode(val)
            carry = (v1 + v2 + carry) // 10
            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next
            cur = cur.next
        return dummy.next


# Runtime 4ms Beats 44.77%   Memory 19.35MB Beats 41.96%
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        def numCal(ls):
            num = 0
            addr = 0
            node = ls
            while node:
                num += node.val * 10**addr
                addr += 1
                node = node.next
            return num
        def numtoLs(n):
            dummy = ListNode()
            node = dummy
            if n == 0:
                return ListNode(0)
            while n > 0:
                node.next = ListNode(n % 10)
                n //= 10
                node = node.next
            return dummy.next
                
        num1 = numCal(l1)
        num2 = numCal(l2)
        ttl = num1 + num2
        res = numtoLs(ttl)
        return res

if __name__ == "__main__":
    from utils.ListNodeModel import listNodecreate
    l1 = listNodecreate([2,4,3])
    l2 = listNodecreate([5,6,4])
    print(Solution().addTwoNumbers(l1,l2))


