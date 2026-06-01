"""
205. Isomorphic Strings
Given two strings s and t, determine if they are isomorphic.
Two strings s and t are isomorphic if the characters in s 
can be replaced to get t.
All occurrences of a character must be replaced with another character 
while preserving the order of characters. 
No two characters may map to the same character, 
but a character may map to itself.
"""

# Runtime 4ms Beats 57.85% Memory 19.24MB Beats 46.98%
class Solution:
    def isIsomorphic(self, s:str, t:str)->bool:
        res  = len(set(zip(s,t))) == len(set(s)) == len(set(t))
        return res


# cross mapping to compare if there is a one to one more mapping
# Runtime 7ms Beats 38.40%   Memory 19.14MB Beats 82.30%
class Solution:
    def isIsomorphic(self,s:str, t:str)->bool:
        if len(s) != len(t):
            return False
        dic_S = {}
        dic_T = {}
        for z, p in zip(s,t):
            if z in dic_S and dic_S[z] != p:
                return False
            if p in dic_T and dic_T[p] != z:
                return False
        return True