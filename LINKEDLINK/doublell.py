class Node:

    def __init__(self, data):
        self.data = data 
        self.next = None 
        self.prev = None 

class DoublyLinkedList:

    def __init__(self):
        self.head = None 

    def insert_at_beginning(self, data):
        new_node = Node(data)
        if self.head:
            new_node.next = self.head
            self.head.prev = new_node 
        self.head = new_node 

    def insert_at_end(self,data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node 
            return 
        temp = self.head 
        while temp.next:
            temp = temp.next 
        temp.next = new_node 
        new_node.prev = temp 

    def insert_after(self, prev_node,data):
        if not prev_node:
            print("The given previous node must be inn the linked list ") 
            return
        new_node = Node(data)
        new_node.next = prev_node.next 
        new_node.prev = prev_node 
        if prev_node.next:
            prev_node.next.prev = new_node 
        prev_node.next = new_node 

    def delete_node(self,key):
        temp = self.head 
        if temp and temp.data == key:
            self.head = temp.next 
            if self.head:
                self.head.prev = None 
            temp = None 
            return 
        while temp and temp.data != key:
            temp = temp.next 
        if not temp:
            print("key not found")
            return 
        if temp.next:
            temp.next.prev = temp.prev
        if temp.prev:
            temp.prev.next = temp.next 
        temp = None 

    def search(self, key):
        temp = self.head
        while temp:
            if temp.data == key:
                return True
            temp = temp.next
        return False

    def print_forward(self):
        temp = self.head
        while temp:
            print(temp.data, end=" <-> ")
            temp = temp.next
        print("None")

    def print_backward(self):
        temp = self.head
        if not temp:
            print("List is empty")
            return
        while temp.next:
            temp = temp.next  
        while temp:
            print(temp.data, end=" <-> ")
            temp = temp.prev
        print("None")

# Example usage
dll = DoublyLinkedList()
dll.insert_at_end(10)
dll.insert_at_end(20)
dll.insert_at_beginning(5)
dll.insert_at_end(30)

dll.print_forward()  # Output: 5 <-> 10 <-> 20 <-> 30 <-> None

dll.insert_after(dll.head.next, 15)
dll.print_forward()  # Output: 5 <-> 10 <-> 15 <-> 20 <-> 30 <-> None

dll.delete_node(10)
dll.print_forward()  # Output: 5 <-> 15 <-> 20 <-> 30 <-> None

print("Search 15:", dll.search(15))  # Output: True
print("Search 100:", dll.search(100))  # Output: False

dll.print_backward()  # Output: 30 <-> 20 <-> 15 <-> 5 <-> None
