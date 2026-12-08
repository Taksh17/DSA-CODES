class Node:
    def __init__(self,value):
        self.value=value
        self.prev=None
        self.next=None

class MyLinkedList(object):
    def __init__(self):
        self.head=None
        self.tail=None
    def get(self, index):
        """
        :type index: int
        :rtype: int
        """
        if index<0:
            return -1
        curr=self.head
        for i in range(index):
            if curr is None:
                return -1
            curr=curr.next
        if curr is None :
            return -1
        return curr.value
    def addAtHead(self, val):
        """
        :type val: int
        :rtype: None
        """
        new_Node=Node(val)
        if(self.head is None and self.tail is None):
            self.head=new_Node
            self.tail=new_Node
        else:
            new_Node.next=self.head
            self.head.prev=new_Node
            self.head=new_Node
    def addAtTail(self, val):
        """
        :type val: int
        :rtype: None
        """
        new_Node=Node(val)
        if self.head is None and self.tail is None:
            self.head=new_Node
            self.tail=new_Node
        else:
            self.tail.next=new_Node
            new_Node.prev=self.tail
            self.tail=new_Node
    def addAtIndex(self, index, val):
        """
        :type index: int
        :type val: int
        :rtype: None
        """
        if(index<0):
            return
        curr=self.head
        count=0
        while curr is not None:
            count+=1
            curr=curr.next
        if(index==0):
            self.addAtHead(val)
        elif(index==count):
            self.addAtTail(val)
        elif(index>count):
            return
        else:
            counter=self.head
            for i in range(index-1):
                counter=counter.next
            new_Node=Node(val)
            nxt=counter.next
            counter.next=new_Node
            new_Node.prev=counter
            new_Node.next=nxt
            nxt.prev=new_Node
    def deleteAtIndex(self, index):
        """
        :type index: int
        :rtype: None
        """
        if index<0 or self.head is None:
            return
        if index==0:
            self.head=self.head.next
            if self.head is not None:
                self.head.prev=None
            else:
                self.tail=None
            return
        curr=self.head
        count=0
        while(curr is not None and count<index):
            curr=curr.next
            count+=1
        if curr is not None:
            curr.prev.next=curr.next
            if curr.next is not None:
                curr.next.prev=curr.prev
            else:
                self.tail=curr.prev
        

            
        


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)