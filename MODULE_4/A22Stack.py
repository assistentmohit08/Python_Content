# 🧱 PART 1 — STACK (LIFO: Last In First Out)

"""🧠 1. What is a Stack?

A Stack is a linear data structure that follows the LIFO (Last In First Out) principle.
👉 The last element you insert is the first one to be removed.
Like a stack of plates — the last plate you put on top is the first you take off."""





# 🎯 2. Real-World Intuition

"""Imagine:
You are stacking books on a table.
You can only remove the top book.
If you want the bottom one, you must remove all the ones above it.

That’s how a stack works — it’s “one-end access”.
📍In real systems:
Undo (Ctrl + Z) → last action undone first.
Browser “Back” button → last page visited first out."""




# ⚙️ 3. Core Operations
"""| Operation   | Meaning                               | Time Complexity |
| ----------- | ------------------------------------- | --------------- |
| `push(x)`   | Insert element `x` at top             | O(1)            |
| `pop()`     | Remove top element                    | O(1)            |
| `peek()`    | Return top element (without removing) | O(1)            |
| `isEmpty()` | Check if stack is empty               | O(1)            |
| `size()`    | Number of elements                    | O(1)            |
"""




# 💡 4. Implementation Logic

# There are 3 main ways to implement stack:

# (A) Using Python List

"""Python’s list supports append() and pop() → behaves like a stack."""

stack = []
stack.append(10)
stack.append(20)
stack.append(30)
print(stack)
stack.pop()
print(stack)




# (B) Using collections.deque

"""Deque = “Double-ended queue” but can be used as stack (faster)."""

print("\n\n another way \n\n")

from collections import deque
stack1 = deque()
stack1.append(10)
stack1.append(20)
print(stack1)
print(stack1.pop())




# (C) Using Custom Class (Interview Favorite)

"""To show you understand stack internally:"""

class stack2:
    def __init__(self):
        # Create empty list to store stack elements
        self.items=[]
    
    def push(self , value):
        # Add element to the END of list (top of stack)
        self.items.append(value)
    
    def pop(self):
          # Check if stack has elements
        if not self.isEmpty():
           # Remove and return last element (top)
            return self.items.pop()
         # If empty, return error message
        return "underflow"

    def peek(self):
        # Return last element WITHOUT removing it
        # self.items[-1] means "last element"
        return self.items[-1] if not self.isEmpty() else "empty stack"
    
    def isEmpty(self):
          # Return True if list is empty, False otherwise
        return len(self.items) == 0
    
    def display(self):
        # show all element (for debugging )
        print(f"stack : {self.items}")
    
    def size(self):
        return len(self.items)

# ===== COMPLETE EXAMPLE WITH TRACE =====
print("=" * 50)
print("STACK OPERATIONS DEMO")
print("=" * 50)

s = stack2()

# Step 1: Push elements
print("\n1️⃣ PUSH operations (add elements)")
print("-" * 50)
s.push(10)
print("push(10)")
s.display()  # Stack: [10]

s.push(20)
print("push(20)")
s.display()  # Stack: [10, 20]

s.push(30)
print("push(30)")
s.display()  # Stack: [10, 20, 30]

s.push(40)
print("push(40)")
s.display()  # Stack: [10, 20, 30, 40]

# Step 2: Peek (view without removing)
print("\n2️⃣ PEEK operation (view top element)")
print("-" * 50)
top = s.peek()
print(f"peek() returns: {top}")
s.display()  # Stack: [10, 20, 30, 40] (no change)

# Step 3: Check size
print("\n3️⃣ SIZE operation")
print("-" * 50)
print(f"size() = {s.size()}")

# Step 4: Pop operations (remove elements)
print("\n4️⃣ POP operations (remove and return top)")
print("-" * 50)
removed = s.pop()
print(f"pop() returns: {removed}")
s.display()  # Stack: [10, 20, 30]

removed = s.pop()
print(f"pop() returns: {removed}")
s.display()  # Stack: [10, 20]

removed = s.pop()
print(f"pop() returns: {removed}")
s.display()  # Stack: [10]

# Step 5: isEmpty check
print("\n5️⃣ isEmpty operation")
print("-" * 50)
print(f"isEmpty() = {s.isEmpty()}")  # False

# Step 6: Pop last element
print("\n6️⃣ POP last element")
print("-" * 50)
removed = s.pop()
print(f"pop() returns: {removed}")
s.display()  # Stack: []
print(f"isEmpty() = {s.isEmpty()}")  # True

# Step 7: Try to pop from empty stack (underflow)
print("\n7️⃣ UNDERFLOW (pop from empty stack)")
print("-" * 50)
result = s.pop()
print(f"pop() on empty stack returns: {result}")  # "underflow"

# Step 8: Peek on empty stack
print("\n8️⃣ PEEK on empty stack")
print("-" * 50)
result = s.peek()
print(f"peek() on empty stack returns: {result}")  # "empty stack"

print("\n" + "=" * 50)
print("END OF DEMO")
print("=" * 50)





# 🚀 5. Example Problem — Balanced Parentheses
"""🧩 Problem:

Given a string with brackets — check if they are properly closed and balanced.
Example:
✅ "({[]})" → Balanced
❌ "(]" → Not Balanced

💭 Intuition:

Every opening bracket must have a corresponding closing bracket in the reverse order —
that’s exactly what Stack does: last opened, first closed."""


print("\n\n balanced parenthesis \n\n")

def isBalanced(expr):
    stack = []
    mapping = {')':'(' , '}':'{' , ']':'['}

    for char in expr:
        if char in '([{':
            stack.append(char)
        elif char in ')]}':
            if not stack or stack[-1] != mapping[char]:
                return False
            stack.pop()
    return not stack

# test
print(isBalanced("{[)]}"))
print(isBalanced("{[]}"))
    