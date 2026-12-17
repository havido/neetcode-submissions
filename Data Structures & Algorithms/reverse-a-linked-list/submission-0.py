# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # use curr, nxt, and temp
        prv = None
        curr = head

        while curr:
            temp = curr.next
            curr.next = prv
            prv = curr
            curr = temp
        
        return prv