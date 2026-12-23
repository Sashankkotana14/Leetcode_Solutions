class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        nums.sort(reverse=True)
        if len(nums)>=k:
            return nums[k-1]
        