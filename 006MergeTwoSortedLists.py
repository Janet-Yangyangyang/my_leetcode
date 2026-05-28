# Definition for singly-linked list.
from typing import Any, List, Optional
class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        class ListNode:
            def __init__(self, val=0, next=None):
                self.val = val
                self.next = next
        def node_create(ls):
            dummy = ListNode()
            tail = dummy
            for i in ls:
                tail.next = ListNode(i)
                tail =  tail.next
            return dummy.next
        
        dummy = ListNode()
        tail =  dummy
        while list1 and list2:
            if list1.val < list2.val:
                tail.next = list1
                list1 =  list1.next
            else:
                tail.next = list2
                list2 = list2.next
            tail = tail.next
        tail.next = list1 if list1 else list2
        return dummy.next
          
        def hdtolist(hd):
            lst_mrg = []
            while hd:
                lst_mrg.append(hd.val)
                hd = hd.next
            return lst_mrg
        
        lst1hd = node_create(list1)
        lst2hd = node_create(list2)
        merge = mergeTwoLists(lst1hd, lst2hd)
        merge_ls = hdtolist(merge)
