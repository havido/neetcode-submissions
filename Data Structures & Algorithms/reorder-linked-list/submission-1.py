# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # observation: 2 halves of a linkedlist: the head half and the tail half
        # tail half has to be reversed
        # so this can be treated as:
            # 1. find midpoint using slow and half pointers
            # 2. reverse second half
            # 3. connect two linked lists

        if not head or not head.next or not head.next.next:
            return head     # head.next.next is already reordered

        slow = head
        fast = head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        # so now slow is midpoint and fast is disposed, change name to curr just to make life easier
        temp = slow.next    # ensure the two halves always diff by 1
        slow.next = None
        slow = temp
        prev = None
        while slow:
            temp = slow.next
            slow.next = prev
            prev = slow
            slow = temp
        
        # now second half is reversed, link two lists (slow is now None so we use prev)
        curr = head
        l1 = head.next
        l2 = prev

        while l1 and l2:
            curr.next = l2
            l2 = l2.next
            curr = curr.next

            curr.next = l1
            l1 = l1.next
            curr = curr.next
        
        if l1:
            curr.next = l1
        if l2:
            curr.next = l2
                    
        return None
