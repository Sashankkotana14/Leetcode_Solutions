class Solution:
    def numSubarrayProductLessThanK(self, nums: list[int], k: int) -> int:
        if k<=1:
            return 0
        count=0
        product=1
        l=0
        
        for r in range(0,len(nums)):
            product*=nums[r]
            while product>=k:
                product//=nums[l]
                l+=1
            count+=r-l+1
        return count                                
        