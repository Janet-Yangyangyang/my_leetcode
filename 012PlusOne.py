from typing import Any, List, Optional
class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        indx = len(digits)-1
        while indx >= 0:
            if digits[indx] < 9:
                digits[indx] += 1
                return digits
            else:
                digits[indx] = 0
                indx -= 1
        return [1]+digits
# Test cases
solution = Solution()
print(solution.plusOne([1,2,3]))  # [1,2,4]
print(solution.plusOne([9]))    # [1,0]
print(solution.plusOne([9,9,9]))  # [1,0,0,0]
print(solution.plusOne([9,8,9]))    # [9,9,0]

"""
我的方法是翻转列表，其实不需要翻转，直接从后往前遍历就可以了，
遇到9就变成0，直到遇到不是9的数，直接加1返回即可，如果全部都是9，那么最后在列表最前面添加1即可。
"""
# class Solution:
#     def plusOne(self, digits: list[int]) -> list[int]:
#         digits.reverse()
#         lastone = len(digits)
#         for i in range(lastone):
#             if digits[i] != 9:
#                 digits[i] += 1
#                 digits.reverse()
#                 return digits
#             else:
#                 digits[i] = 0

#         if digits[-1] == 0:
#             digits.append(1)
#         digits.reverse()
#         return digits
    
# solution = Solution()
# print(solution.plusOne([9,9,9]))  # [1,0,0,0]
# print(solution.plusOne([9]))  # [1,0]
# print(solution.plusOne([9,8,9]))    # [9,9,0]
