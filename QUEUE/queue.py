'''from collections import deque

queue = deque()

queue.append(10)
queue.append(20)
queue.append(30)
print("Queue after appending: ", list(queue))

print("Dequeued: ", queue.popleft())

print(list(queue))'''

class Queue:
    def __init__(self):
        self.queue = []

    def enqueue(self, item):
        self.queue.append(item)
        print(f"Enqueued: {item}")

    def dequeue(self):
        if not self.is_empty():
            self.queue.pop()
        else:
            print("Queue is empty")

    def front(self):
        if not self.is_empty():
            return f"Front: {self.queue[0]}"
        else:
            return None
        
    def is_empty(self):
        return len(self.queue) == 0
    
    def length(self):
        return len(self.queue)
    
    def display(self):
        print("Queue: ", self.queue)

if __name__ == "__main__":

    q = Queue()
    q.enqueue(10)
    q.enqueue(20)
    q.enqueue(30)
    q.enqueue(40)
    q.display()
    q.front()
    q.dequeue()
    q.dequeue()
    q.length()
    q.display()
    