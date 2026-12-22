class Node:
    def __init__(self,val):
        self.val = val
        self.next = None
class SinglyLinkedList:
    def __init__(self):
        self.head = None
    def middle(self):
        slow = self.head
        fast = self.head
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next
        return slow.val
sll = SinglyLinkedList()
sll.head = Node(10)
sll.head.next = Node(20)
sll.head.next.next = Node(30)
sll.head.next.next.next = Node(40)
sll.head.next.next.next.next = Node(50)
sll.head.next.next.next.next.next = Node(60)
print(sll.middle())