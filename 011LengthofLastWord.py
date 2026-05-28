from typing import Any, List, Optional
class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        ls = s.split(" ")
        ls.reverse()
        for i in ls:
            if i:
                return len(i)
            
# Test cases
solution = Solution()
print(solution.lengthOfLastWord("Hello World"))  # 5
print(solution.lengthOfLastWord("   fly me   to   the moon  "))  #