# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def isPalindrome(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: bool
        """
        slow=head
        fast=head
        while(fast.next is not None and fast.next.next is not None):
            slow=slow.next
            fast=fast.next.next
        prev=None
        curr=slow.next
        slow.next=None
        while(curr is not None):
            nxt=curr.next
            curr.next=prev
            prev=curr
            curr=nxt
        first=head
        second=prev
        while(first is not None and second is not None):
            if(first.val!=second.val):
                return False
            else:
                first=first.next
                second=second.next
        return True
        