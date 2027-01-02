class Solution:
    def removeElements(self, head: ListNode | None, val: int) -> ListNode | None:
        nums = []
        temp = head
        while temp:
            nums.append(temp.val)
            temp = temp.next
        l = 0
        while l < len(nums):
            if nums[l] == val:
                nums.pop(l)
            else:
                l += 1
        if len(nums) == 0:
            return None
        temp = head
        for i in range(0, len(nums)):          
            temp.val = nums[i]
            if i == len(nums) - 1:
                temp.next = None
            else:
                temp = temp.next
        return head