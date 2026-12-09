class Solution(object):
    def runningSum(self, nums):
        sum=0
        l=[]
        for i in range(0,len(nums)):
            sum+=nums[i]
            l.append(sum)
        return l
        
        
        
       