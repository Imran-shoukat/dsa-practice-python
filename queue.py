from collections import deque

class Queue:
    def __init__(self):
        self.queue = deque()
        self.size = 0
    def enqueue(self, item):
        self.queue.append(item)
        self.size += 1
    def dequeue(self):
        if self.size == 0:
            return None
        self.size -= 1
        return self.queue.popleft()


    def front(self):
        if self.size == 0:
            return None
        return self.queue[0]
    def isempty(self):
        return self.size == 0
q1 = Queue()
q1.enqueue(1)
q1.enqueue(2)
q1.enqueue(3)
q1.dequeue()
print(q1.front())
print(q1.size)