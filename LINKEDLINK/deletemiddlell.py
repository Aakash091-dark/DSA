class Node:

    def __init__(self, data):
        self.data = data 
        self.next = None

class delete_middle:

    def __init__(self):
        self.head = None

    def del_middle(self, head):
        if not head or not head.next:
            return None
        slow, fast, prev = head, head, None
        while fast.next and fast.next.next:
            prev, fast , slow = slow, slow.next, fast.next.next
        prev.next = slow.next 
        return head 
    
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

dm = delete_middle()
new_head = dm.del_middle(head)

print("List after deleting the middle node:")
print_list(new_head)