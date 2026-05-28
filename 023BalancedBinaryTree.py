from collections import deque
from typing import Optional

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# recursive solution
class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def height(node):
            if not node:
                return 0
            left = height(node.left)
            if left == "imbalenced":  #为什么不是返回False，因为False在python中是0，和上面的return 0 冲突
                return "imbalenced"
            right = height(node.right)
            if right == "imbalenced":
                return "imbalenced"
            if abs(left - right) > 1:
                return "imbalenced"
            return max(left, right) + 1
        return height(root) != "imbalenced"

# # stack solution stantard answer
# class Solution:
#     def isBalanced(self, root: TreeNode | None) -> bool:
#         if not root:
#             return True
#         stack = [(root, False)]
#         height = {}
#         while stack:
#             node, visited = stack.pop()
#             if not node:
#                 continue
#             if visited:
#                 left_h = height.get(node.left, 0)
#                 right_h = height.get(node.right, 0)
#                 if abs(left_h - right_h) > 1:
#                     return False
#                 height[node] = max(left_h, right_h) + 1
#             else:
#                 stack.append((node, True))
#                 stack.append((node.right, False))
#                 stack.append((node.left, False))
#         return True

"""
stack solution
通过查找左右子树的最大深度，这个方法总事对测试用例覆盖不全,
因为：Balaced Binary Tree需要的是每个节点都满足平衡条件，
也就是每个节点左右子树高度差都不能大于1；
这个解决方案只看了根节点平衡，所以不可取
"""
# class Solution:
#     def isBalanced(self, root: TreeNode | None) -> bool:
#         if not root:
#             return True
#         if not root.left and not root.right:
#             return True
#         que_l = deque([root.left])
#         que_r = deque([root.right])
#         depth_l = 0
#         while que_l:
#             lsl = [0]
#             for i in range(len(que_l)):
#                 node = que_l.popleft()
#                 if node:
#                     lsl.append(1)
#                     que_l.append(node.left)
#                     que_l.append(node.right)
#             depth_l += max(lsl)
#         depth_r = 0
#         while que_r:
#             lsr = [0]
#             for i in range(len(que_r)):
#                 node = que_r.popleft()
#                 if node:
#                     lsr.append(1)
#                     que_r.append(node.left)
#                     que_r.append(node.right)
#             depth_r += max(lsr)
#         return abs(depth_l - depth_r) <= 1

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
solution = Solution()
ls = [1,None,2,None,3]
# ls = [3,9,20,None,None,15,7]
# ls = [1,2,2,3,3,None,None,4,4]
root = treeBuilder(ls)
print(solution.isBalanced(root))

