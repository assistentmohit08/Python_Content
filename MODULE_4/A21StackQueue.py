"""| Concept          | Real-World Analogy                                                      | Key Idea                                                                                      |
| ---------------- | ----------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| **Stack (LIFO)** | Stack of plates/books — last one you put is first you take.             | **Last In, First Out (LIFO)** — perfect for *undo/redo, recursion, parentheses check*.        |
| **Queue (FIFO)** | Line of people waiting for tickets — first one to come is first served. | **First In, First Out (FIFO)** — perfect for *task scheduling, printer queue, BFS traversal*. |
"""






"""So:
👉 Stack = Reverse order logic (useful when you go back or undo something).
👉 Queue = Straight order logic (useful when you go forward or process in sequence)."""





# 🧩 STEP 2: Implementation Basics

# 🧱 Stack

# There are 2 main ways:

# using list : (simple , but resizing may occur )

"""stack = []
stack.append(10)
stack.append(20)
print(stack)
print(stack.pop())
"""

# using collection.deque (efficient push/pop)
"""
from collections import deque
stack =deque()
stack.append(10)
stack.append(100)
print(stack)
stack.pop()
print(stack)"""



# 🚦 Queue

# Using List (inefficient due to shifting elements)
"""queue = []
queue.append(10)
queue.append(20)
print(queue)
queue.pop(0)
print(queue)
"""


# using deque(effecient O(1) operations)
"""from collections import deque
queue = deque()
queue.append(10)
queue.append(20)
print(queue)
queue.popleft()
print(queue)"""




# ⚙️ STEP 3: Core Operations
"""| Operation  | Stack       | Queue       |
| ---------- | ----------- | ----------- |
| Insertion  | `push()`    | `enqueue()` |
| Deletion   | `pop()`     | `dequeue()` |
| Peek / Top | `stack[-1]` | `queue[0]`  |
| Order      | LIFO        | FIFO        |
"""





# 🧮 STEP 4: Applications (and why they matter)
"""| Problem                            | Uses                                             | Data Structure  |
| ---------------------------------- | ------------------------------------------------ | --------------- |
| **Balanced Parentheses**           | Check if every “(” has a matching “)”            | Stack           |
| **Next Greater Element**           | For each element, find next greater to right     | Stack           |
| **Postfix Evaluation**             | Evaluate arithmetic expressions                  | Stack           |
| **Browser Back Button / Undo**     | Reverse previous actions                         | Stack           |
| **BFS Traversal / Task Queue**     | Process items in order                           | Queue           |
| **CPU Scheduling / Printer Queue** | Serve requests in order                          | Queue           |
| **Circular Queue**                 | Reuse space efficiently (used in OS, networking) | Queue           |
| **LRU Cache**                      | Track recently used elements                     | Queue + HashMap |
"""





# 🔥 STEP 8: Real-World Connection

"""Stack: Used in compiler parsing, undo systems, browser history, recursion.

Queue: Used in OS process scheduling, network packet buffering, customer service systems, simulation systems."""