"""
171. Excel Sheet Column Number
Given a string columnTitle that represents the column title as appears in an Excel sheet, 
return its corresponding column number.
"""
# Runtime 0ms Beats 100.00%   Memory 19.19MB Beats 83.61%
class Solution:
    def titleToNumber(self, columnTitle: str) -> int:
        tmp_ls = list(columnTitle)
        rst = 0
        for i in tmp_ls:
            remainder = ord(i)-ord('A') + 1
            rst = 26 * rst + remainder
        return rst
    

# Runtime 0ms Beats 100.00%   Memory 19.19MB Beats 83.56%
class Solution:
    def titleToNumber(self, columnTitle: str) -> int:
        res = 0
        power = len(columnTitle) - 1
        for c in columnTitle:
            val = ord(c) - ord('A') + 1
            res += val * (26 ** power)
            power -= 1
        return res

# Runtime 0ms Beats 100.00%   Memory 19.29MB Beats 46.45%
class Solution:
    def titleToNumber(self, columnTitle: str) -> int:
        res = 0
        pwr = 0
        for c in columnTitle[::-1]:
            res += (ord(c) - ord("A") + 1) * 26 ** pwr
            pwr += 1
        return res