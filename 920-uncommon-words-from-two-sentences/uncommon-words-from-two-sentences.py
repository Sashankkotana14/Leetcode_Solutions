class Solution:
    def uncommonFromSentences(self, s1: str, s2: str) -> list[str]:
        l1=list(s1.split())
        l2=list(s2.split())
        l= l1+l2
        r=[]
        for i in l:
            if l.count(i)==1:
                r.append(i)
        return r        


        
       
        