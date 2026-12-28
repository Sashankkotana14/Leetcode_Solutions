class Solution:
    def minimumPrefixLength(self, nums: List[int]) -> int:
        count=0
        for i in range(0,len(nums)-1):
            if nums[i]>=nums[i+1]:

                count=i+1
        return count       
        