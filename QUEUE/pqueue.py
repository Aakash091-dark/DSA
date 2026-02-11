import heapq 

class pqueue:
    def __init__(self):
        self.heap = []

    def enqueue(self, item, priority):
        heapq.heappush(self.heap, (-priority, item))  # Max-heap (higher priority first)

    def dequeue(self):
        return heapq.heappop(self.heap)[1] if self.heap else None  # Return dequeued item
    
    def peek(self):
        return self.heap[0][1] if self.heap else None  # Return highest priority item

    def __str__(self):
        return str([(item, -priority) for priority, item in self.heap])  # Convert to readable format

# Example Usage
a = pqueue()
a.enqueue("a", 1)
a.enqueue("b", 2)

print(a)           # Output: [('b', 2), ('a', 1)]
print(a.peek())    # Output: 'b' (highest priority)
print(a.dequeue()) # Output: 'b'
print(a)           # Output: [('a', 1)]
print(a.dequeue()) # Output: 'a'
print(a.dequeue()) # Output: None (queue empty)
