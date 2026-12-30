class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        f=sorted(t)
        i=sorted(s)
        if i==f:
            return True
        else:
            return False    
        