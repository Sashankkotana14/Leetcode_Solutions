# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:
        nums=[]
        temp=head
        while temp:
            nums.append(temp.val)
            temp=temp.next
        left-=1
        right-=1    
        te=0
        while left<right:
            te=nums[left]
            nums[left]=nums[right]
            nums[right]=te
            left+=1
            right-=1
        temp=head
        for i in range(0,len(nums)):
            temp.val=nums[i]
            temp=temp.next
        return head            
        