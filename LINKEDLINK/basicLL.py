class Node:

    def __init__(self, data):
        self.data = data 
        self.next = None

class LinkedList:

    def __init__(self):
        self.head = None

    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head 
        self.head = new_node 
    
    def insert_at_end(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node 
            return 
        temp = self.head 
        while temp.next:
            temp = temp.next
        temp.next = new_node 

    def insert_after(self, prev_node, data):
        if not prev_node:
            print("the given previous node must be in the linked list ")
            return 
        new_node = Node(data)
        new_node.next = prev_node.next 
        prev_node.next = new_node 

    def delete_node(self, key):
        temp = self.head 
        if temp and temp.data == key:
            self.head = temp.next 
            temp = None 
            return 
        prev = None 
        while temp and temp.data != key:
            prev = temp 
            temp = temp.next 
        if not temp:
            print("key not found")
            return 
        prev.next = temp.next 
        temp = None 

    def search(self, key):
        temp = self.head 
        while temp:
            if temp.data == key:
                return True 
            temp = temp.next 
        return False 
    
    def print_list(self):
        temp = self.head 
        while temp:
            print(temp.data, end = " -> ")
            temp = temp.next 
        print(" None")

llist = LinkedList()
llist.insert_at_end(10)
llist.insert_at_end(20)
llist.insert_at_beginning(5)
llist.insert_at_end(30)

llist.print_list()  # Output: 5 -> 10 -> 20 -> 30 -> None

llist.insert_after(llist.head.next, 15)
llist.print_list()  # Output: 5 -> 10 -> 15 -> 20 -> 30 -> None

llist.delete_node(10)
llist.print_list()  # Output: 5 -> 15 -> 20 -> 30 -> None

print("Search 15:", llist.search(15))  # Output: True
print("Search 100:", llist.search(100))