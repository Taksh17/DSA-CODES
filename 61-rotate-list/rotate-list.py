# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def rotateRight(self, head, k):
        """
        :type head: Optional[ListNode]
        :type k: int
        :rtype: Optional[ListNode]
        """
        if head is None or head.next is None:
            return head
        count=0
        curr=head
        while(curr is not None):
            count+=1
            curr=curr.next
        k=k%count
        curr=head
        while(curr.next is not None):
            curr=curr.next
        curr.next=head
        curr=head
        for i in range(count-k-1):
            curr=curr.next
        newhead=curr.next
        curr.next=None
        return newhead

        