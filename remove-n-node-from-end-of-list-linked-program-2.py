class Node:
    def __init__(self, val):
        self.val = val
        self.next = None
class SinglyLinkedList:
    def __init__(self):
        self.head = None
    def cycle(self):
        slow = self.head
        fast = self.head
        n = 3
        for i in range(n):
            fast = fast.next
        if fast == None:
            return self.head.next
        while fast.next is not None:
            slow = slow.next
            fast = fast.next
        slow.next = slow.next.next
        return self.head
s1 = SinglyLinkedList()
s1.head = Node(10)
s1.head.next = Node(20)
s1.head.next.next = Node(30)
s1.head.next.next.next = Node(40)
s1.head.next.next.next.next = Node(50)
s1.head.next.next.next.next.next = Node(60)
s1.head = s1.cycle()
t = s1.head
while t is not None:
    print(t.val, end=" ")
    t = t.next