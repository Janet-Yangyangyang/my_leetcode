"""
119.Pascal'sTriangleII
Given an integer rowIndex, return the rowIndexth (0-indexed) row of the Pascal's triangle.
each number is the sum of the two numbers directly above it as shown:
"""

from typing import Optional, List

# 只构造了第rowIndex行，
# 时间 O(n²)，空间 O(n)。
class Solution:
    def getRow(self, rowIndex: int) -> List[int]:
        row = [0] * (rowIndex + 1)
        row[0] = 1
        for i in range(1, rowIndex + 1):
            for j in range(i, 0, -1):
                row[j] += row[j - 1]
        return row

# test cases
solution = Solution()
print(solution.getRow(3))  # [1,3,3,1]




# # 构造了整个杨辉三角，最后返回了第rowIndex行。
# # 时间 O(n²)，空间 O(n²)。
# class Solution:
#     def getRow(self, rowIndex: int) -> List[int]:
#         res = []
#         for i in range(rowIndex+1):
#             row = [1] * (i + 1)
#             for j in range(1, i):
#                 row[j] = res[i-1][j-1] + res[i-1][j]
#             res.append(row)
#         return res[-1] if res else res
    

