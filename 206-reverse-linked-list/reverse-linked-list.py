# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:

        nums=[]
        temp=head
        while temp:
            nums.append(temp.val)
            temp=temp.next
        le=0    
        l=0
        r=len(nums)-1
        while l<r:
            le=nums[l]
            nums[l]=nums[r]
            nums[r]=le
            l+=1
            r-=1
        temp=head
        for i in range(0,len(nums)):
            temp.val=nums[i]
            temp=temp.next
        return head          







        
            




































        