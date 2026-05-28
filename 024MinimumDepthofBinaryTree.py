"""
Minimum Depth of Binary Tree
The minimum depth is the number of nodes along the shortest path from the root node down to the nearest leaf node.
Note: A leaf is a node with no children.
root 到leaf节点的距离
root是leaf,return 0 
root本身不是leaf: root到 一个本身不是null,左右都是null的子node
"""


# recursive solution 
from collections import deque
from typing import Optional
from utils.TreeNodeModel import TreeNode


class Solution:
    def minDepth(self, root:Optional[TreeNode])->int:
        if not root:
            return 0
        if not root.left:
            return 1 + self.minDepth(root.right)
        if not root.right:
            return 1 + self.minDepth(root.left)
        else:
            return 1+ min(self.minDepth(root.left), self.minDepth(root.right))


# queue BFS
class Solution:
    def minDepth(self, root:Optional[TreeNode])->int:
        if not root:
            return 0
        stack = deque([root])
        height = 0
        while stack:
            height += 1
            for i in range(len(stack)):
                node = stack.popleft()
                if not node.left and not node.right:
                    # stop this is the target leaf node
                    return height
                if node.left:
                    stack.append(node.left)
                if node.right:
                    stack.append(node.right)


# stack solution:DFS
class Solution:
    def minDepth(self, root:Optional[TreeNode])->int:
        if not root:
            return 0 
        stack = deque((root,1))
        mn_depth = float('inf')
        while stack:
            node, dpt = stack.pop()
            if dpt >= mn_depth:
                continue
            if not node.left and not node.right:
                mn_depth = min(mn_depth, dpt)
                continue
            if node.left:
                stack.append((node.left, dpt+1))
            if node.right:
                stack.append((node.right, dpt+1))
        return mn_depth