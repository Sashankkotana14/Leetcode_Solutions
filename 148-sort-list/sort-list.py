# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def sortList(self, head: ListNode | None) -> ListNode | None:
        l=[]
        temp=head
        while temp:
            
            l.append(temp.val)
            temp=temp.next
        l=sorted(l)
        temp=head
        for i in range(0,len(l)):
            temp.val=l[i]
            temp=temp.next
        return head    
        
        
        
        