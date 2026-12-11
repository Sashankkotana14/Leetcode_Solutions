class Solution:
    def kthSmallestPrimeFraction(self, arr: list[int], k: int) -> list[int]:
        l=[]
        for i in range(len(arr)):
            for j in range(i+1,len(arr)):
                value=arr[i]/arr[j]
                l.append((value,arr[i],arr[j]))
        l.sort()
        return [l[k-1][1], l[k-1][2]]         
