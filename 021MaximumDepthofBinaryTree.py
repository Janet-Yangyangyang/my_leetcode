"""
Given the root of a binary tree, return its maximum depth.
A binary tree's maximum depth is the number of nodes along the longest path 
from the root node down to the farthest leaf node.
Example 1:  Input: root = [3,9,20,null,null,15,7]   Output: 3
Example 2:  Input: root = [1,null,2]    Output: 2
    The number of nodes in the tree is in the range [0, 104].
    -100 <= Node.val <= 100
"""
# Definition for a binary tree node.
from collections import deque
from typing import Any, Optional, List

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# stack solution BFS
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        queue = deque([root])
        treeDepth = 0
        while queue:
            treeDepth += 1
            for i in range(len(queue)):      # why for loop here? because we need to process all nodes in the current level before moving to the next level, so we need to know how many nodes are in the current level, which is the length of the queue at the beginning of the loop.
                cur = queue.popleft()
                if cur.left:
                    queue.append(cur.left)
                if cur.right:
                    queue.append(cur.right)
        return treeDepth


# recursive solution
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        return 0 if not root else 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))


# Build a binary tree from level order list
def treeBuilder(ls):
    if not ls:
        return None
    root = TreeNode(ls[0])
    queue = deque([root])
    i = 1
    while i< len(ls) and queue:
        cur = queue.popleft()
        if ls[i]:
            cur.left = TreeNode(ls[i])
            queue.append(cur.left)
        i += 1
        if i< len(ls) and ls[i]:
            cur.right = TreeNode(ls[i])
            queue.append(cur.right)
        i += 1
    return root


# test case
if __name__ == "__main__":
    solution = Solution()
    ls = [3,9,20,None,None,15,7]
    # ls = [1,None,2]
    root = treeBuilder(ls)
    print("左边",solution.maxDepth(root.left))
    print(solution.maxDepth(root.right))
