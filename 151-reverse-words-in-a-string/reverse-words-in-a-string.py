class Solution(object):
    def reverseWords(self, s):
        s=s.split()
        temp=0
        l=0
        r=len(s)-1
        while l<=r:
            
            temp=s[l]
            s[l]=s[r]
            s[r]=temp
            
            l+=1
            r-=1
        return " ".join(s)       





        