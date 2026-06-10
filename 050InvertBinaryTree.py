"""
226. Invert Binary Tree
Given the root of a binary tree, invert the tree, and return its root.
"""
from typing import Optional
from utils.TreeNodeModel import TreeNode, create_binary_tree

# stack solution 
# Runtime 0ms Beats 100.00%   Memory 19.28MB Beats 60.63%

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        stack = [root]
        while stack:
            node = stack.pop()
            if node:
                tmp = node.left
                node.left = node.right
                node.right = tmp
                stack.append(node.left)
                stack.append(node.right)
        return root

# recursive solution
# Runtime 0ms Beats 100.00%   Memory 19.32MB Beats 21.81%

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return root
        node = root.left
        root.left = root.right
        root.right = node
        self.invertTree(root.left)
        self.invertTree(root.right)
        return root