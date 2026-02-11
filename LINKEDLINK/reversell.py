class Node:

    def __init__(self, data):
        self.data = data 
        self.next = None

class reversell:

    def __init__(self):
        self.head = None

    def rev(self, head):
        prev, curr = None, head 
        while curr:
            temp = curr.next 
            curr.next = prev
            prev = curr 
            curr = temp 
        return prev 
    
def print_list(head):
    curr = head 
    while curr:
        print(curr.data, end = " -> ")
        curr = curr.next 
    print("None")

head = Node(1)
head.next = Node(2)
head.next.next = Node(3)
head.next.next.next = Node(4)
head.next.next.next.next = Node(5)

print("Original list:")
print_list(head)

a = reversell()
new_head = a.rev(head)

print("Reversed list:")
print_list(new_head) 