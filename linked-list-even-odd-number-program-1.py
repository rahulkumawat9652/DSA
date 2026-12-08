class Node:
    def __init__(self,val):
        self.val = val
        self.next = None
class SinglyLinkedList:
    def __init__(self):
        self.head = None
    def cycle(self):
        if self.head is None or self.head.next is None:
            return self.head
        values = []
        temp = self.head
        while temp:
            values.append(temp.val)
            temp = temp.next.next if temp.next else None
        temp = self.head.next
        while temp:
            values.append(temp.val)
            temp = temp.next.next if temp.next else None
        temp = self.head
        index = 0
        while temp is not None:
            temp.val = values[index]
            index += 1
            temp = temp.next
        return self.head
s1 = SinglyLinkedList()
s1.head = Node(10)
s1.head.next = Node(20)
s1.head.next.next = Node(30)
s1.head.next.next.next = Node(40)
s1.head.next.next.next.next = Node(50)
s1.head.next.next.next.next.next = Node(60)
temp = s1.cycle()
while temp:
    print(temp.val, end=" ")
    temp = temp.next