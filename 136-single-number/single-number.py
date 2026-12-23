class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        r=0
        for num in nums:
            r=r^num
        return r    
        