# Definition for a binary tree node.
"""
Given the roots of two binary trees p and q, 
Check if these Two binary trees are considered the same if they are structurally identical, 
and the nodes have the same value.
Example 1:  Input: p = [1,2,3], q = [1,2,3]         Output: true
Example 2:  Input: p = [1,2],   q = [1,null,2]      Output: false
Example 3:  Input: p = [1,2,1], q = [1,1,2]         Output: false
"""

from typing import Optional, List
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
"""
迭代方法
"""
class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        stack = [(p, q)]
        if not p and not q:
            return True
        if not p or not q or p.val != q.val:
            return False
        while stack:
            node_p, node_q = stack.pop()
            if not node_p and not node_q:
                continue                # 最后会返回True，所以不用直接返回True
            if not node_p or not node_q or node_p.val != node_q.val:
                return False
            stack.append((node_p.left, node_q.left))
            stack.append((node_p.right, node_q.right))
        return True



"""
=================================
递归解法，非常快，但是占用内存较多，因为每次递归都会创建一个新的函数调用栈。
=================================
"""
# class Solution:
#     def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
#         if not p and not q:
#             return True
#         if not p or not q or q.val != p.val:
#             return False
#         return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)



"""
错误的解法，
直接比较中序遍历的结果，无法区分树的结构，
比如下面两棵树的中序遍历结果都是[1, 2, 3]，但它们不是同一棵树。
    1         1
     \         \
      2         3
       \         \
        3         2
"""
# class Solution:
#     def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
#         stack = []
#         res = {"pp":[p],"qq":[q]}
#         for i in res:
#             cur = res[i].pop()
#             while cur or stack:
#                 while cur:
#                     stack.append(cur)
#                     cur = cur.left
#                 cur = stack.pop()
#                 res[i].append(cur.val)
#                 cur = cur.right
#         return  len(res["pp"])==len(res["qq"]) and res["pp"]==res["qq"]




