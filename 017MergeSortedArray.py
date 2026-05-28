from typing import List,Optional
class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        if n==0:
            nums1 = nums1
        else:
            numtemp = nums1[0:m]+nums2
            numtemp.sort()
            for i in range(len(numtemp)):
                nums1[i] = numtemp[i]
                    