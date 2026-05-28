"""
145. Binary Tree Postorder Traversal
Given the root of a binary tree, return the postorder traversal of its nodes' values.
Example 1: Input: root = [1,null,2,3]  Output: [3,2,1]
"""

from typing import Optional
from utils.TreeNodeModel import TreeNode, createTreeNode
from typing import List


# The stack solution1
# Runtime 0ms Beats 100.00%   Memory 19.32MB  Beats 28.28%
class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        res = []
        stack = []
        temp = None
        node = root
        while node or stack:
            while node:
                stack.append(node)
                node = node.left
            node = stack[-1]
            if not node.right or node.right == temp:
                res.append(node.val)
                stack.pop()
                temp = node
                node = None
            else:
                node = node.right
        return res


# the stack solution2
# Runtime 0ms  Beats 100.00%   Memory 19.20MB Beats 67.91%
class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        res = []
        if not root:
            return res
        stack = [root]
        while stack:
            node = stack.pop()
            res.append(node.val)
            if node.left:
                stack.append(node.left)
            if node.right:
                stack.append(node.right)
        return res[::-1]
    

# the recursive solution
# Runtime 0ms Beats 100.00%   Memory 19.27MB Beats 67.91%
class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        res = []
        def dfs(node):
            if not node:
                return
            dfs(node.left)
            dfs(node.right)
            res.append(node.val)
        dfs(root)
        return res