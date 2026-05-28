"""
112. Path Sum
Given the root of a binary tree and an integer targetSum, 
return true if the tree has a root-to-leaf path such that 
adding up all the values along the path equals targetSum.
"""

from typing import Any, Optional, List
from utils.TreeNodeModel import TreeNode
from collections import deque

# recursive solution
# Path Sum
# recursive solution
class Solution:
    def hasPathSum(self, root:Optional[TreeNode], targetSum:int)->bool:
        if not root:
            return False
        if not root.left and not root.right:
            return root.val == targetSum
        targetSum -= root.val 
        return (self.hasPathSum(root.left, targetSum) or self.hasPathSum(root.right, targetSum))


# stack solution DFS-formal
class Solution:
    def hasPathSums(self,root:Optional[TreeNode],targetSum:int)->bool:
        if not root:
            return False
        stack = [(root, root.val)]
        while stack:
            node, valsum = stack.pop()
            if not node.left and not node.right:
                if valsum = targetSum:
                    return True
            if node.left:
                stack.append((node.left, valsum + node.left.val))
            if node.right:
                stack.append((node.right, valsum + node.right.val))
        return False








