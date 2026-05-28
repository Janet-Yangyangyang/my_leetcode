from typing import Any, List, Optional
class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        mapping = {')': '(', '}': '{', ']': '['}
        
        for char in s:
            if char in mapping:
                top_element = stack.pop() if stack else '#'
                maped = mapping[char]
                if mapping[char] != top_element:
                    return False
            else:
                stack.append(char)
        
        return not stack

# Test cases
solution = Solution()
print(solution.isValid("(})}"))   # False
print(solution.isValid("({[]})"))   # True
print(solution.isValid("()[]{}")) # True
print(solution.isValid("()"))     # True
print(solution.isValid("(]"))     # False
print(solution.isValid("([)]"))   # False





# class Solution:
#     def isValid(self, s: str) -> bool:
#         ref = {"(": ")", "[": "]", "{": "}"}
#         lenth = len(s)
#         for idx in range(len(s)-1):
#             if s[idx] in ref.keys():
#                 right = ref.get(s[idx])
#                 if s[idx+1] != right and s[lenth-1-idx] != right:
#                     return False
#         return True

# # Test cases
# solution = Solution()
# print(solution.isValid("()[]{}")) # True
# print(solution.isValid("()"))     # True
# print(solution.isValid("(]"))     # False
# print(solution.isValid("([)]"))   # False