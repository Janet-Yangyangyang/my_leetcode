class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
def listNodecreate(nums):
    dummy = ListNode()
    tail = dummy
    for i in nums:
        tail.next = ListNode(i)
        tail = tail.next
    return dummy.next