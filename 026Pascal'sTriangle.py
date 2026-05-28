"""
118. Pascal's Triangle
Given an integer numRows, return the first numRows of Pascal's triangle. 
each number is the sum of the two numbers directly above it as shown:
Example 1:  Input: numRows = 5      Output: [[1],[1,1],[1,2,1],[1,3,3,1],[1,4,6,4,1]]
"""
from typing import Optional, List


class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        res = []
        for i in range(numRows):
            row = [1] * (i + 1)
            for j in range(1, i):
                row[j] = res[i-1][j-1] + res[i-1][j]
            res.append(row)

        return res


# test cases
solution = Solution()
print(solution.generate(5))  # [[1],[1,1],[1,2,1],[1,3,3,1],[1,4,6,4,1]]