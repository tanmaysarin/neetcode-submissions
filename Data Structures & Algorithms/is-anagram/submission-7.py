class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        hashs = {}
        hasht = {}

        for i, j in zip(s, t):
            hashs[i] = hashs.get(i, 0) + 1
            hasht[j] = hasht.get(j, 0) + 1
        
        return hashs == hasht