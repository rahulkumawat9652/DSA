class Node:
    def __init__(self, val):
        self.val = val
        self.next = None
class SinglyLinkedList:
    def __init__(self):
        self.head = None
    def reverse(self):
        temp = self.head
        stack = []
        while temp is not None:
            stack.append(temp.val)
            temp = temp.next
        temp = self.head
        while temp is not None:
            e = stack.pop()
            temp.val = e
            temp = temp.next
        return self.head
s1 = SinglyLinkedList()
s1.head = Node(10)
s1.head.next = Node(20)
s1.head.next.next = Node(30)
s1.head.next.next.next = Node(40)
s1.head.next.next.next.next = Node(50)
s1.head.next.next.next.next.next = Node(60)
s1.reverse()
temp = s1.head
while temp is not None:
    print(temp.val, end=" ")
    temp = temp.next