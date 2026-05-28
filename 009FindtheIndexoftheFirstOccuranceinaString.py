"""
test: runtime 0ms, memory 19.38MB
in, not in 判断是不是在字符串中，index()方法返回第一次出现的位置，如果没有找到会抛出异常，
find()方法返回第一次出现的位置，如果没有找到会返回-1
"""
from typing import Any, List, Optional
# class Solution:
#     def strStr(self, haystack: str, needle: str) -> int:
#         if not needle or not haystack:
#             return -1
#         if needle in haystack:
#             idx = haystack.index(needle)
#             return idx
#         else:
#             return -1

"""
test: runtime 0ms, memory 19.38MB
the Recommended solution is to use the built-in find() method of the string class, 
which returns the index of the first occurrence of the substring (needle) in the string (haystack). 
If the substring is not found, it returns -1.
 This approach has a time complexity of O(n) and a space complexity of O(1).
"""
class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        return haystack.find(needle)    
