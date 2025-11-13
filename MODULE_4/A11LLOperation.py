# 🧠 Step 1: Intuition
"""When you insert a new node, you’re just reconnecting links (pointers) —
you’re not shifting elements like arrays.

Imagine adding a new coach in a train 🚆
You just change connections between coaches."""


# ⚙️ Step 2: Code Setup (Using previous class)

class Node:
    def __init__(self , data):
        self.data = data
        self.next = None
    
class LinkedList:
    def __init__(self):
        self.head = None
    
    def insert_at_begin(self , data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self , data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node
    
    def insert_at_pos(self , position , data):
        new_node = Node(data)
        if position == 0:
            new_node.next = self.head
            self.head = new_node
            return
        current = self.head
        for _ in range(position - 1):
            if not current:
                raise IndexError("position out of range")
            current = current.next
        new_node.next = current.next
        current.next = new_node

    def display(self):
        current = self.head
        while(current):
            print(current.data, end=" -> ")
            current = current.next
        print("None")
    
    def delete_from_begin(self):
        if not self.head:
            print("list is empty")
            return
        self.head = self.head.next


    def delete_from_end(self):
        if not self.head:
            print("list is empty")
            return 
        if not self.head.next:
            self.head=None
            return
        current = self.head
        while current.next.next:
            current = current.next
        current.next = None

    def delete_by_value(self,key):
        if not self.head:
            print("list is empty")
            return
        
        if self.head.data == key:
            self.head = self.head.next
            return
        
        current = self.head
        prev = None
        while current and current.data != key:
            prev = current
            current = current.next

        if not current:
            print("value not found error")
            return 
        prev.next = current.next
# create a linkedlist 
ll = LinkedList()
ll.insert_at_begin(1)
ll.insert_at_end(2)
ll.insert_at_end(4)
ll.insert_at_pos(0,0)
ll.display()
ll.delete_from_begin()
ll.display()

# 1️⃣ Insert at the Beginning
"""Logic:

Create a new node
Point new node’s next to the current head
Update head to this new node"""

        
# 🧩 2️⃣ Insert at the End
"""
We already have a method similar to this called append.
Let’s understand the logic again clearly.

Logic:

Traverse to the last node (where next is None)

Link the new node at the end
"""

# 🧩 3️⃣ Insert at Specific Position (Middle)

"""Logic:

Traverse till (position - 1)

Connect new node’s next to current’s next

Connect cu
rrent’s next to new node"""

# 🧩 1️⃣ Delete from Beginning

"""Logic:
If list is empty → nothing to delete
Move the head pointer to the next node
The previous head is automatically removed by garbage collector"""

# 🧩 2️⃣ Delete from End

"""Logic:
Traverse until you reach the second last node
Set its next to None
Handle edge case: list has only one element"""

# 🧩 3️⃣ Delete by Value (Specific Node)

"""Logic:
Search for node with the target value
Keep track of previous node
When found, link previous node’s next to current’s next"""

