"""
Binary Tree Preorder Traversal
"""
from collections import deque
from typing import List, Optional
from utils.TreeNodeModel import TreeNode, createTreeNode


# standard solution:
# Runtime 0ms  Beats 100.00%   Memory 19.15MB  Beats 92.52%
class Solution:
    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        res = []
        def dfs(node):
            if not node:
                return
            res.append(node.val)   # 先根
            dfs(node.left)        # 左
            dfs(node.right)       # 右
        dfs(root)
        return res


# my solution
# Runtime 2ms Beats 2.20%   Memory 19.22MB Beats 67.85%
class Solution:
    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        res = []
        if not root:
            return res
        stack = deque([root])
        while stack:
            node = stack.pop()               
            res.append(node.val)
            if node.right:
                stack.append(node.right)
            if node.left:
                stack.append(node.left)
        return res


