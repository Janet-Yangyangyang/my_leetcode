"""
168. Excel Sheet Column Title
Given an integer columnNumber, return its corresponding column title as it appears in an Excel sheet.
For example:  A -> 1  B -> 2  C -> 3  Z -> 26  AA -> 27  AB -> 28 
"""

# Runtime 2ms Beats 8.58%   Memory 19.25MB Beats 67.22%

# ord('A')  65
# chr(ord('A'))  'A'
class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        res = []
        while columnNumber > 0:
            columnNumber -= 1
            remainder = columnNumber % 26
            res.append(chr(ord('A')+remainder))
            columnNumber //= 26
        return ''.join(reversed(res))