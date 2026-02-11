class Stack:
    
    def __init__(self):
        self.stack = []

    def push(self,items):
        self.stack.append(items)
        print(f"{items} pushed.")

    def pop(self):
        if self.stack is not None and len(self.stack) > 0:
            #self.stack.pop()
            #print(f"POPED.")
            pop_item = self.stack.pop()
            print(f"Poped item: {pop_item}")
            return pop_item
        else:
            return None
    
    def peek(self):
        print(f"Top Element: {self.stack[-1]}")
    

a = Stack()
a.push(4) 
a.push(5)
a.push(6)
a.push(9)
a.push(1)
a.push(2)
a.pop()
a.pop()
a.peek()
print(a.stack)
