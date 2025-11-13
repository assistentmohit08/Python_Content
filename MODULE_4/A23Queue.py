# 🚦 PART 2 — QUEUE (FIFO: First In First Out)
"""🧠 1. What is a Queue?

A Queue is a linear data structure that follows FIFO (First In First Out) order.

👉 The first element inserted is the first one to be removed.

Like a line of people waiting for a bus — the person who came first leaves first."""





# 🎯 2. Real-World Intuition
"""
Imagine a queue at a ticket counter:
You join at the end (rear).
The person at the front gets served first.
Once served, they leave and everyone moves up.
That’s how Queue works — processing in order of arrival.

📍In real systems:
Print job scheduling
OS task queue
BFS traversal in graphs
Message queues in backend systems
"""





# ⚙️ 3. Core Operations
"""| Operation    | Meaning                   | Time |
| ------------ | ------------------------- | ---- |
| `enqueue(x)` | Add element at rear       | O(1) |
| `dequeue()`  | Remove element from front | O(1) |
| `front()`    | Peek front element        | O(1) |
| `isEmpty()`  | Check if queue is empty   | O(1) |
| `size()`     | Count elements            | O(1) |
"""






# 💡 4. Implementation Logic

# (A) Using List (inefficient)

"""Because removing from index 0 → shifts all elements."""

queue = []
queue.append(10)
queue.append(20)
print(queue)
print(queue.pop(0))




# (B) Using collections.deque (best)

"""Deque supports append() and popleft() in O(1)."""

from collections import deque
queue1 = deque()
queue1.append(10)
queue1.append(20)
print(queue1)
print(queue1.popleft())




# (C) Using Custom Class
# ...existing code...
class queue2:
    def __init__(self):
        # internal list holds queue items; index 0 is the front
        self.items = []

    def enqueue(self, value):
        # add value at the rear (end of list)
        self.items.append(value)

    def dequeue(self):
        # remove from front if not empty; else return underflow message
        if not self.isEmpty():
            return self.items.pop(0)   # O(n) for list; deque.popleft() is O(1)
        return "Underflow"

    def isEmpty(self):
        # True if no items
        return len(self.items) == 0

    def front(self):
        # peek at front element without removing
        return self.items[0] if not self.isEmpty() else "Empty"

    def size(self):
        # return number of elements
        return len(self.items)

    def display(self):
        # show queue state (front is left)
        print(f"Queue (front -> rear): {self.items}")

# demo / trace
queueDemo = queue2()

print("\n-- QUEUE DEMO --")
print("Initial state:")
queueDemo.display()               # []

print("\nEnqueue 10, 20, 30")
queueDemo.enqueue(10)
queueDemo.enqueue(20)
queueDemo.enqueue(30)
queueDemo.display()               # [10, 20, 30]

print("\nPeek front element:")
print("front() ->", queueDemo.front())  # 10

print("\nDequeue (should remove 10):")
print("dequeue() ->", queueDemo.dequeue())  # 10
queueDemo.display()                          # [20, 30]

print("\nDequeue (should remove 20):")
print("dequeue() ->", queueDemo.dequeue())  # 20
queueDemo.display()                        # [30]

print("\nEnqueue 40")
queueDemo.enqueue(40)
queueDemo.display()                        # [30, 40]

print("\nDequeue remaining items:")
print("dequeue() ->", queueDemo.dequeue())  # 30
print("dequeue() ->", queueDemo.dequeue())  # 40
queueDemo.display()                        # []

print("\nTry dequeue on empty queue:")
print("dequeue() ->", queueDemo.dequeue())  # "Underflow"
print("front() ->", queueDemo.front())      # "Empty"
print("-- END DEMO --\n")
# ...existing code...