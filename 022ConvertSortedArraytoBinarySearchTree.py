"""
Convert Sorted Array to Binary Search Tree
Given an integer array nums where the elements are sorted in ascending order, convert it to a height-balanced binary search tree.
A height-balanced binary tree: is a binary tree in which the depth of the two subtrees of every node never differs by more than one.
"""
from typing import List, Optional, Any
from collections import deque
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# class Solution:
#     def sortedArrayToBST(self, nums: List[int]) -> Optional[TreeNode]:
#         if not nums:
#             return None
#         mid = len(nums) // 2
#         root = TreeNode(nums[mid])
#         root.left = self.sortedArrayToBST(nums[:mid])
#         root.right = self.sortedArrayToBST(nums[mid + 1:])
#         return root


class Solution:
        def sortedArrayToBST(self, nums):
            if not nums:
                return None
            n = len(nums)
            mid = (0 + n) // 2          
            # 为什么是 (0 + n - 1) // 2 ？如果直接用长度除以二，根节点就会偏右，像[1,3]这个case就会输出3,1,1
            # 但是我有测试了(0+n//2)也可以通过测试
            root = TreeNode(nums[mid])
            stack = deque()
            stack.append((0, mid - 1, root, True))
            stack.append((mid + 1, n - 1, root, False))
            while stack:
                l, r, parent, is_left = stack.popleft()
                if l > r:
                    continue
                mid = (l + r) // 2
                node = TreeNode(nums[mid])
                if is_left:
                    parent.left = node
                else:
                    parent.right = node
                stack.append((l, mid - 1, node, True))
                stack.append((mid + 1, r, node, False))
            return root


# test case
if __name__ == "__main__":
    solution = Solution()
    # nums = [-10, -3, 0, 5, 9]
    nums = [1, 3]
    # nums = [0]
    root = solution.sortedArrayToBST(nums)
    # Function to print the tree in level order
    def print_level_order(root: Optional[TreeNode]) -> None:
        if not root:
            return
        queue = deque([root])
        while queue:
            node = queue.popleft()
            print(node.val, end=' ')
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
    print_level_order(root)