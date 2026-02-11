class QueueUsingStack:
    def __init__(self):
        self.stack1 = []  # Main stack
        self.stack2 = []  # Helper stack

    def enqueue(self, item):
        self.stack1.append(item)  # Push to stack1

    def dequeue(self):
        if not self.stack1 and not self.stack2:
            return "Queue is Empty!"

        if not self.stack2:  # Transfer elements only when stack2 is empty
            while self.stack1:
                self.stack2.append(self.stack1.pop())

        return self.stack2.pop()  # Pop from stack2 (Front of queue)

    def peek(self):
        if not self.stack1 and not self.stack2:
            return "Queue is Empty!"
        return self.stack2[-1]  # Peek front element

    def is_empty(self):
        return not self.stack1 and not self.stack2

    def __str__(self):
        return " -> ".join(map(str, self.stack2[::-1] + self.stack1)) or "Queue is Empty!"

# Example Usage
queue = QueueUsingStack()
queue.enqueue(1)
queue.enqueue(2)
queue.enqueue(3)

print(queue)         # Output: 1 -> 2 -> 3
print(queue.dequeue())  # Output: 1
print(queue)         # Output: 2 -> 3
print(queue.peek())  # Output: 2
print(queue.dequeue())  # Output: 2
print(queue.dequeue())  # Output: 3
print(queue.dequeue())  # Output: Queue is Empty!
