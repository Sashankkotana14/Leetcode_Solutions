class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        
        l=[]
        for i in range(0,len(nums)):
            sqrt=nums[i]**2
            l.append(sqrt)  
        return sorted(l)      

    
        