# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        curr = head
        for i in range(n):
            curr = curr.next
        
        rmv = head
        dummy = ListNode(0, head)
        prv = dummy

        while curr:
            curr = curr.next
            prv = rmv
            rmv = rmv.next
        
        # now we have to remove rmv
        prv.next = rmv.next
        del rmv

        return dummy.next
        
