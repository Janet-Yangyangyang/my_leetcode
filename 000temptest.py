# from collections import deque

# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# def binaryTreeBuild(ls2):
#     if not ls2 or not ls2[0]:
#         return None
#     root = TreeNode(ls2[0])
#     queue = deque([root])
#     i = 1
#     w = len(ls2)
#     while i < w and queue:
#         cur = queue.popleft()
#         if ls2[i]:
#             cur.left = TreeNode(ls2[i])
#             queue.append(cur.left)
#         i += 1
#         if i < w and ls2[i]:
#             cur.right = TreeNode(ls2[i])
#             queue.append(cur.right)
#         i += 1
#     return root

# # for debug:
# ls2 = [1, 2, 3, None, None, 4, 5]
# root = binaryTreeBuild(ls2)


# class Foo:
#     def __init__(self,name):
#         self.name = name
#     def __str__(self):
#         return self.name
    
# obj = Foo("test")
# print(obj)
# print(__name__)  # __main__
# # 打印当前py文件名
# print(__doc__)  # None

from typing import AnyStr, List, Optional, Tuple, Union, SupportsInt
# binaty str to interger
class Solution1:
    def bintoInt1(self, binstr:str)->int:
        tmpls = list(binstr[::-1])
        pwr = 0 
        res = 0
        for t in tmpls:
            res += int(t)*2**pwr
            pwr += 1
        return res


class Solution2:
    def bintoInt2(self, binstr: str) -> int:
        tmp_ls = list(binstr)
        rst = 0
        for i in tmp_ls:
            rst = 2 * rst + int(i)
        return rst

# test case
s = Solution1()
print(s.bintoInt1("1010"))  # 11
s = Solution2()
print(s.bintoInt2("1010"))  # 11