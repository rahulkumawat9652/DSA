class Node:
    def __init__(self,val):
        self.val = val
        self.next = None
class SinglyLinkedList:
    def __init__(self):
        self.head = None
    def middle(self):
        n = 0
        temp = self.head
        while temp is not None:
            n += 1
            temp = temp.next
        temp = self.head
        for i in range(0, n // 2):
            temp = temp.next
        return temp.val
sll = SinglyLinkedList()
sll.head = Node(10)
sll.head.next = Node(20)
sll.head.next.next = Node(30)
sll.head.next.next.next = Node(40)
sll.head.next.next.next.next = Node(50)
sll.head.next.next.next.next.next = Node(60)
print(sll.middle())