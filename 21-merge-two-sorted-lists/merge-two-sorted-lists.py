# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def mergeTwoLists(self, list1, list2):
        """
        :type list1: Optional[ListNode]
        :type list2: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        dummy=ListNode(0)
        curr=dummy
        i=list1
        j=list2
        while(i is not None and j is not None):
            if(i.val<=j.val):
                curr.next=i
                i=i.next
                curr=curr.next
            else:
                curr.next=j
                j=j.next
                curr=curr.next
        while(i is not None):
            curr.next=i
            i=i.next
            curr=curr.next
        while(j is not None):
            curr.next=j
            j=j.next
            curr=curr.next
        return dummy.next
        