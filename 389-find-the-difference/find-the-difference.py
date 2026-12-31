class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        for i in range(0,len(t)):
            if t.count(t[i])>s.count(t[i]):
                return t[i]

           
        