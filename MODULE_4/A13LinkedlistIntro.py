# 🧠 1️⃣ What is a Linked List?
"""
A Linked List is a linear data structure like an array, but instead of storing elements contiguously in memory,
it stores nodes connected by pointers.

Each Node has:

data: stores the value
next: address (reference) of the next node"""




# 📘 Array vs Linked List (Key Difference)
"""| Feature            | Array                      | Linked List                       |
| ------------------ | -------------------------- | --------------------------------- |
| Storage            | Continuous memory          | Scattered memory (dynamic)        |
| Size               | Fixed                      | Dynamic (can grow/shrink anytime) |
| Access time        | O(1) (direct index access) | O(n) (sequential traversal)       |
| Insertion/Deletion | Costly (need shifting)     | Easy (just change links)          |
| Extra Memory       | None                       | Uses extra pointer (next/prev)    |
"""





# 💡 Why Linked List?
"""
Because arrays are static — you can’t easily grow or shrink them.
Linked lists are dynamic — they grow as per need using pointers."""





# 🧱 2. Types of Linked Lists
"""| Type                           | Structure                           | Direction          | Key Feature                    |
| ------------------------------ | ----------------------------------- | ------------------ | ------------------------------ |
| **Singly Linked List (SLL)**   | Head → Node1 → Node2 → ... → None   | Forward only       | Simple one-way connection      |
| **Doubly Linked List (DLL)**   | None ← Node1 ⇄ Node2 ⇄ Node3 → None | Forward & backward | Has `next` and `prev` pointers |
| **Circular Linked List (CLL)** | Node1 → Node2 → ... → NodeN → Node1 | Circular           | Last node links to first       |
"""





# Singly Linked List (SLL)

class Node:
    def __init__(self , data):
        self.data = data
        self.next = None

class LL:
    def __init__(self ):
        self.head = None
    
    def append(self , data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return 
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = new_node
    
    # INSERT OPERATIONS :- 
    def insert_at_begin(self , data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
    
    def insert_at_end(self  , data):
        self.append(data)
    
    def insert_at_pos(self , data , pos):
        new_node = Node(data)

        if pos == 0:
            self.insert_at_begin(data)
            return
        
        curr = self.head
        for _ in range(pos - 1):
            if curr is None:
                return
            curr = curr.next
        new_node.next = curr.next
        curr.next = new_node
    

    # DELETE OPERATIONS 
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

    
    def print_list(self):
        curr = self.head
        while curr:
            print(curr.data , end=" -> ")
            curr=curr.next
        print("None")


    def reverse(self):
        prev = None
        curr = self.head
        while curr:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node
        self.head = prev
    
    def find_middle(self):
        slow = fast = self.head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next 
        return slow.data

    def detect_loop(self):
        slow = fast = self.head
        while  fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                return True
        return False
    
ll = LL()
ll.append(1)
ll.append(2)
ll.append(3)
ll.print_list()

ll.insert_at_pos(2.5 , 2)
ll.print_list()

ll.delete_by_value(2.5)
ll.print_list()

ll.reverse()
ll.print_list()

middle = ll.find_middle()
print(middle)

print(ll.detect_loop())