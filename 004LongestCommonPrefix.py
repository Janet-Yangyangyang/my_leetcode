"""

"""
from typing import Any, List, Optional
class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        if not strs:
            return ""
        prefix = strs[0]
        for s in strs[1:]:
            # 不断缩短 prefix，直到它是 s 的前缀
            while not s.startswith(prefix):
                prefix = prefix[:-1]
                if not prefix:
                    return ""
        return prefix

# Test cases
solution = Solution()
print(solution.longestCommonPrefix(["dog","racecar","car"]))     # ""
print(solution.longestCommonPrefix(["flower","flow","flight"]))  # "fl"
print(solution.longestCommonPrefix(["ab","a"]))                  # "a"



# # 备选方案
# class Solution:
#     def longestCommonPrefix(self, strs: list[str]) -> str:
#         if not strs:
#             return ""
            
#         for i in range(len(strs[0])):
#             char = strs[0][i]
#             # 检查这一列其他字符串是否都相同
#             for s in strs[1:]:
#                 if i >= len(s) or s[i] != char:
#                     return strs[0][:i]
                    
#         # 全部匹配，说明第一个字符串就是答案
#         return strs[0]

# # Test cases
# solution = Solution()
# print(solution.longestCommonPrefix(["ab","a"]))                  # "a"
# print(solution.longestCommonPrefix(["dog","racecar","car"]))     # ""
# print(solution.longestCommonPrefix(["flower","flow","flight"]))  # "fl"

