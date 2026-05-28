from  typing import Any, Optional, List
from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def isSymmetric(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True
        stack = [(root.left, root.right)]
        while stack:
            node_left, node_right = stack.pop()
            if not node_left and not node_right:
                continue
            if not node_left or not node_right or node_left.val != node_right.val:
                return False
            stack.append((node_left.left, node_right.right))
            stack.append((node_left.right, node_right.left))
        return True