class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        l=[]
        for i in range(0,len(nums)):
            for j in range(i+1,len(nums)):
                if (nums[i]+nums[j])==target:
                    if i not in l:
                        if j not in l:

                           l.append(i)
                           l.append(j)
        return l            
                

        