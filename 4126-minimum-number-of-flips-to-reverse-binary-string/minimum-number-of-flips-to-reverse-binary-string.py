class Solution(object):
    def minimumFlips(self, n):
        s=bin(n)[2:]
        rev=s[::-1]
        count=0
        for i in range(0,len(s)):
            if s[i]!=rev[i]:
                count+=1
        return count        
