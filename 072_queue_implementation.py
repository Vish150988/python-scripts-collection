
from collections import deque

class Queue:
    \"""A simple queue implementation using deque.\"""
    def __init__(self):
        self.items = deque()

    def is_empty(self):
        return not self.items

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        return self.items.popleft()

    def size(self):
        return len(self.items)

if __name__ == "__main__":
    q = Queue()
    q.enqueue('a')
    q.enqueue('b')
    print(f"Queue: {q.items}")
    print(f"Dequeued: {q.dequeue()}")
    print(f"Queue after dequeue: {q.items}")
