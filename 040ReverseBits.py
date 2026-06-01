"""
190. Reverse Bits
Reverse bits of a given 32 bits signed integer.

Example 1:
Input: n = 43261596
Output: 964176192
Integer	    Binary
43261596	00000010100101000001111010011100
964176192	00111001011110000010100101000000
"""

# string reversal solution
# Runtime 32ms Beats 99.36% Memory 19.18MB Beats 64.37%
def reverseBit(n:int)->int:
    nb =  format(n,'032b')
    nnb =  nb[::-1]
    return int(nnb, 2)



# bit manipulation solution
# Runtime 47ms Beats 50.93% Memory 19.23MB Beats 29.01%
class Solution:
    def reverseBits(self, n: int) -> int:
        lens = 32
        res = 0
        for l in range(lens):
            res<<=1
            res|=(n&1)
            n>>=1
        return res