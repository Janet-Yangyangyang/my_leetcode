"""
222. Count Complete Tree Nodes
Given the root of a complete binary tree, return the number of the nodes in the tree.
According to Wikipedia, every level, except possibly the last, 
is completely filled in a complete binary tree, 
and all nodes in the last level are as far left as possible.
It can have between 1 and 2h nodes inclusive at the last level h.
Design an algorithm that runs in less than O(n) time complexity.
"""


from utils.TreeNodeModel import TreeNode
from typing import Optional


# Runtime 5ms Beats 26.97% Memory 23.69MB Beats 83.80%
class Solution:
    def countNodes(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        nods = 1
        left = self.countNodes(root.left)
        right = self.countNodes(root.right)
        nods += (left + right)
        return nods



# Runtime 1ms Beats 51.54%  Memory 23.87MB Beats 19.01%

class Solution:
    def countNodes(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        stack = [root]
        nods = 0
        while stack:
            node = stack.pop()
            if node:
                nods += 1
                stack.append(node.right)
                stack.append(node.left)
        return nods