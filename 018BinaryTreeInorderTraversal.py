"""
94. Binary Tree Inorder Traversal 二叉树中序遍历，即左中右
Given the root of a binary tree, return the inorder traversal of its nodes' values.
Example 1:  Input: root = [1,null,2,3]                          --> Output: [1,3,2]
Example 2:  Input: root = [1,2,3,4,5,null,8,null,null,6,7,9]    -->Output: [4,2,6,5,7,1,3,9,8]
"""
from collections import deque
from typing import List, Optional
from utils.TreeNodeModel import TreeNode, createTreeNode
"""
迭代解法，使用栈来模拟递归的过程，先访问左子树，再访问根节点，最后访问右子树。
"""
class Solution:
    def inorderTraversal(self, root) -> List[int]:
        res = []
        stack = deque()
        curr = root
        while curr or stack:
            while curr:
                stack.append(curr)
                curr = curr.left
            curr = stack.pop()
            res.append(curr.val)
            curr = curr.right
        return res


# Test cases
# solution = Solution()
# arr1_tree = createTreeNode([1, 2, 3, 4, 5, 6, 7])
# print(solution.inorderTraversal(arr1_tree))  # Output: [4, 2, 5, 1, 6, 3, 7]
# arr1_tree = createTreeNode([1, None, 2, 3])
# print(solution.inorderTraversal(arr1_tree))  # Output: [1, 3, 2]
# arr2_tree = createTreeNode([])
# print(solution.inorderTraversal(arr2_tree))  # Output: []


"""
递归解法，先访问左子树，再访问根节点，最后访问右子树。
"""
# class Solution:
#     def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
#         res = []
#         def dfs(node):
#             if not node:
#                 return
#             dfs(node.left)      # 1. 左
#             res.append(node.val) # 2. 中（根）
#             dfs(node.right)     # 3. 右
#         dfs(root)
#         return res


# # testcase
# nc = buildTree([1,2,None,4,5,6])
# print(nc.val)          # 1




"""
for debug:
binary tree serialization and deserialization,
"""
# from collections import deque
# from typing import List, Optional
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
# def tree_to_level_order(root: Optional[TreeNode]) -> List:
#     if not root:
#         return []
#     result = []
#     queue = deque([root])
#     while queue:
#         node = queue.popleft()
#         if node:
#             result.append(node.val)
#             queue.append(node.left)   # 即使是 None 也要加入
#             queue.append(node.right)
#         else:
#             result.append(None)       # 记录 null 占位
#     # 关键步骤：去除尾部连续的 None（省略）
#     while result and result[-1] is None:
#         result.pop()
#     return result
