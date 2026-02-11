class Node:

    def __init__(self,data):
        self.data = data 
        self.next = None 

class LinkedList:

    def __init__(self):
        self.head = None 

    def insert_at_end(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node 
            return 
        temp = self.head 
        while temp.next:
            temp = temp.next
        temp.next = new_node 

    def merge_sort(self, head):
        if not head or not head.next :
            return head 
        middle = self.get_middle(head)
        next_to_middle = middle.next
        middle.next = None 
        left = self.merge_sort(head)
        right = self.merge_sort(next_to_middle)
        return self.sorted_merge(left,right)
    
    def get_middle(self, head):
        if not head:
            return head 
        slow, fast = head, head 
        while fast.next and fast.next.next:
            slow= slow.next 
            fast = fast.next.next 
        return slow
    
    def sorted_merge(self, left, right):
        if not left:
            return right 
        if not right:
            return left 
        if left.data <= right.data:
            r = left 
            r.next = self.sorted_merge(left.next , right )
        else:
            r = right 
            r.next = self.sorted_merge(left,right.next)
        return r 
    
    def sort(self):
        self.head = self.merge_sort(self.head)

    def print_list(self):
        temp = self.head 
        while temp :
            print(temp.data, end = " -> ")
            temp = temp.next 
        print("None")

ll = LinkedList()
ll.insert_at_end(4)
ll.insert_at_end(2)
ll.insert_at_end(1)
ll.insert_at_end(3)
ll.insert_at_end(5)

print("Unsorted List:")
ll.print_list()  # Output: 4 -> 2 -> 1 -> 3 -> 5 -> None

ll.sort()

print("Sorted List:")
ll.print_list()