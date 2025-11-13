# 🧩 What is a Linked List?

"""A Linked List is a linear data structure, just like an array —
but instead of storing data in a continuous memory block,
it stores data in nodes connected by links (pointers)."""


# 🧱 Structure of a Node
"""Each node contains:

[ data | next ]

data → actual value (like number or name)
next → pointer/reference to the next node

So visually:
10 → 20 → 30 → 40 → None

Here,
10 is connected to 20
20 to 30
30 to 40
40 points to None (end of list)"""



# ⚙️ Why use Linked List instead of Array?
"""| Arrays                               | Linked Lists                                   |
| ------------------------------------ | ---------------------------------------------- |
| Fixed size                           | Dynamic size                                   |
| Insertion/deletion costly (shifting) | Easy insertion/deletion (just change pointers) |
| Stored in continuous memory          | Stored anywhere; connected via pointers        |
"""




# Simple Example

# node structure

class Node:
    def __init__(self , data):
        self.data  = data
        self.next = None
    
class LL:
    def __init__(self):
        self.head = None

    # insert at end 
    def append(self , data):
        new_node = Node(data) # create new box
        if self.head is None: # if no box yet
            self.head = new_node
            return
        # otherwise go till last node
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    # display kist
    def display(self):
        curr = self.head
        while curr:
            print(curr.data , end=" -> ")
            curr = curr.next
        print("None")

# example 
ll = LL()
ll.append(10)
ll.append(20)
ll.append(30)
ll.display()




"""# Define a Node
class Node:
    def __init__(self, data):
        self.data = data      # Store data
        self.next = None      # Pointer to next node

# Define Linked List
class LinkedList:
    def __init__(self):
        self.head = None      # Initially empty list

    # Method to add node at the end
    def append(self, data):
        new_node = Node(data)
        if not self.head:     # If list is empty
            self.head = new_node
            return
        current = self.head
        while current.next:   # Traverse till last node
            current = current.next
        current.next = new_node

    # Method to print linked list
    def display(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")
"""


