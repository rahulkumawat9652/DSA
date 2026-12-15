class Node:
    def __init__(self, val):
        self.val = val
        self.next = None
class SinglyLinkedList:
    def __init__(self):
        self.head = None
    def cycle(self):
        length = 0
        temp = self.head
        n = 6
        while temp is not None:
            length += 1
            temp = temp.next
        if length == n:
            new_head = self.head.next
            return new_head
        position_to_stap = length - n
        temp = self.head
        count = 1
        while count <position_to_stap:
            temp = temp.next
            count += 1
        temp.next = temp.next.next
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