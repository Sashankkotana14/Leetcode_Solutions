class Solution:
    def concatWithReverse(self, nums: list[int]) -> list[int]:
        n=nums.copy()
        n.reverse()
        for i in range(0,len(n)):
            nums.append(n[i])
        return nums    
              