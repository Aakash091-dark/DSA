class minstack:

    def __init__(self):
        self.stack = []
        self.min_s = []

    def push(self, x: int) -> None:
        self.stack.append(x)
        if not self.min_s or x <= self.min_s[-1]:
            self.min_s.append(x)

    def pop(self):
        if self.stack:
            if self.stack[-1] == self.min_s[-1]:
                self.min_s.pop()
            return self.stack.pop()

    def top(self):
        if self.stack:
            return self.stack[-1]
        return None

    def get_min(self):
        if self.min_s:
            return self.min_s[-1]
        return None


min_stack = minstack()
min_stack.push(3)
min_stack.push(5)
print(min_stack.get_min())  # Output: 3
min_stack.push(2)
min_stack.push(1)
print(min_stack.get_min())  # Output: 1
min_stack.pop()
print(min_stack.get_min())  # Output: 2
min_stack.pop()
print(min_stack.top())
