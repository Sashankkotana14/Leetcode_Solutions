class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        l=[]
        
        for i in range(0,len(arr)):
            count=0
            for j in range(0,len(arr)):
                if arr[i]==arr[j]:
                    count+=1
            if count==1:
                l.append(arr[i])
        if len(l)>=k:
            return l[k-1]   
        return ""       

                        

                   
        