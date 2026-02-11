class CircularQueue:
    def __init__(self, size):
        self.size = size
        self.queue = [None] * size  # Fixed-size list
        self.front = self.rear = -1  # Pointers

    def enqueue(self, item):
        if (self.rear + 1) % self.size == self.front:
            print("Queue is Full!")
            return
        
        if self.front == -1:  # First element
            self.front = 0
        self.rear = (self.rear + 1) % self.size
        self.queue[self.rear] = item

    def dequeue(self):
        if self.front == -1:
            print("Queue is Empty!")
            return None
        
        item = self.queue[self.front]
        if self.front == self.rear:  # Only one element left
            self.front = self.rear = -1  # Reset queue
        else:
            self.front = (self.front + 1) % self.size
        return item

    def peek(self):
        return None if self.front == -1 else self.queue[self.front]

    def __str__(self):
        if self.front == -1:
            return "Queue is Empty!"
        result = []
        i = self.front
        while True:
            result.append(self.queue[i])
            if i == self.rear:
                break
            i = (i + 1) % self.size
        return " -> ".join(map(str, result))

# Example Usage
cq = CircularQueue(3)
cq.enqueue(1)
cq.enqueue(2)
cq.enqueue(3)  # Queue is full

print(cq)      # Output: 1 -> 2 -> 3
print(cq.dequeue())  # 1
print(cq)      # Output: 2 -> 3
cq.enqueue(4)
print(cq)      # Output: 2 -> 3 -> 4









