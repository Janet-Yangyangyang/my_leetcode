"""
in Roman numeral system, there are seven different symbols: I, V, X, L, C, D and M.
2 is written as II, just two ones added together. 
12 is written as XII, which is simply X + II. 
27 is written as XXVII, which is XX + V + II.
    I can be placed before V (5) and X (10) to make 4 and 9. 
    X can be placed before L (50) and C (100) to make 40 and 90. 
    C can be placed before D (500) and M (1000) to make 400 and 900.

"""

from typing import Any, List, Optional
class Solution:
    def romanToInt(self, s: str) -> int:
        symbols = {
            'I': 1,
            'V': 5,
            'X': 10,
            'L': 50,
            'C': 100,
            'D': 500,
            'M': 1000
        }
        ttl = 0
        idx = len(s)-1 # start from the last one
        while idx > 0:  # the boundle problem:str range
            ccur_num = symbols[s[idx]]
            ccurlft_num = symbols[s[idx-1]]
            if ccur_num > ccurlft_num:
                temp_num = ccur_num - ccurlft_num
                ttl += temp_num
                idx -= 2
            else:
                ttl += ccur_num
                idx -= 1
        if idx == 0:
            ccur_num = symbols[s[idx]]
            ttl += ccur_num
        return ttl
    
# Test cases
solution = Solution()
print(solution.romanToInt("LVIII"))   # 58
print(solution.romanToInt("MCMXCIV")) # 1994
print(solution.romanToInt("III"))     # 3
print(solution.romanToInt("IV"))      # 4 
print(solution.romanToInt("IX"))      # 9

