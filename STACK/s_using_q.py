from collections import deque

class SusingQ:

    def __init__(self):
        self.q1 = deque()
        self.q2 = deque()

    def push(self,item):
        self.q1.append(item)

    def pop(self):
        if not self.q1:
            return None 
        while len(self.q1) > 1:
            self.q2.append(self.q1.popleft())
        return self.q1.popleft()
    
    def peek(self):
        if not self.q1:
            return "Stack is Empty"
        return self.q1[-1]
    
    def __str__(self):
        return " -> ".join(map(str, reversed(self.q1))) or "Stack is empty"

stack = SusingQ()
stack.push(1)
stack.push(2)
stack.push(3)

print(stack)        # Output: 3 -> 2 -> 1
print(stack.pop())  # Output: 3
print(stack)        # Output: 2 -> 1
print(stack.peek()) # Output: 2
print(stack.pop())  # Output: 2
print(stack.pop())  # Output: 1
print(stack.pop())  # Output: Stack is Empty!