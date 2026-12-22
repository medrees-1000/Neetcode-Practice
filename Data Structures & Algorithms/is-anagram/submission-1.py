class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        from collections import Counter 
        if len(s) != len(t):
            return False
        s = Counter(s)
        t = Counter(t)

        return s==t