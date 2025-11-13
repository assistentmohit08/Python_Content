# 🔹 1. What is a Doubly Linked List (DLL)?
"""
A Doubly Linked List is a type of Linked List where each node contains three parts:

Data

Pointer to next node

Pointer to previous node

So, you can move forward and backward through the list."""




# 🧠 Visualization
"""None <- [Prev | 10 | Next] <-> [Prev | 20 | Next] <-> [Prev | 30 | Next] -> None


head → points to the first node
tail → last node’s next is None
Each node’s prev points back to the previous node"""





# 🔍 2. Difference Between Singly & Doubly Linked List
"""| Feature           | Singly Linked List              | Doubly Linked List                 |
| ----------------- | ------------------------------- | ---------------------------------- |
| Direction         | Forward only                    | Forward + Backward                 |
| Memory            | Less (1 pointer/node)           | More (2 pointers/node)             |
| Reverse traversal | ❌ Not possible                  | ✅ Easy                             |
| Deletion          | Needs previous pointer manually | Direct (since `prev` exists)       |
| Complexity        | Simpler                         | Slightly complex but more flexible |
"""




# 🧱 3. Building a Doubly Linked List in Python

class Node:
    def __init__(self , data):
        self.data = data
        self.next = None
        self.prev = None
    
class DoublyLL:
    def __init__(self):
        self.head = None
    
    def insert_at_begin(self , data):
        new_node = Node(data)
        new_node.next = self.head
        if self.head:
            self.head.prev = new_node
        self.head = new_node
    
    def insert_at_end(self , data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = new_node
        new_node.prev = curr
    
    def insert_at_pos(self , data , pos ):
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
        if curr.next:
            curr.next.prev = new_node
        curr.next = new_node
        new_node.prev = curr
    

    # delete operations :-
    def delete_from_begin(self):
        if not self.head:
            return
        self.head = self.head.next
        if self.head:
            self.head.prev = None
        
    def delete_from_end(self):
        if not self.head:
           return
        curr = self.head
        while curr.next:
          curr = curr.next
        if curr.prev:
           curr.prev.next = None
        else:
             self.head = None

    def delete_by_value(self, key):
         curr = self.head
         while curr and curr.data != key:
             curr = curr.next
         if not curr:
             return
         if curr.prev:
             curr.prev.next = curr.next
         else:
             self.head = curr.next
         if curr.next:
             curr.next.prev = curr.prev

    def print_forward(self):
        curr = self.head
        while curr:
            print(curr.data , end=" <-> ")
            last = curr
            curr = curr.next
        print("None")

    def print_backward(self):
        curr = self.head
        if not curr:
            return
        
        while curr.next:
            curr = curr.next

        while curr:
            print(curr.data , end=" <-> ")
            curr = curr.prev
        print("None")
    
    def reverse(self):
        temp = None
        curr = self.head

        while curr:
            temp = curr.prev
            curr.prev = curr.next
            curr.next = temp
            curr = curr.prev
        if temp:
            self.head = temp.prev


ll = DoublyLL()

ll.insert_at_begin(1)
ll.insert_at_end(2)
ll.insert_at_end(3)
ll.insert_at_end(4)
ll.print_forward()

ll.delete_from_end()
ll.print_forward()
ll.print_backward()





# 🎯 Interview-Level Concepts from DLL
"""| Concept         | Question                    | Logic                        |
| --------------- | --------------------------- | ---------------------------- |
| Traversal       | Print list forward/backward | Use `next` and `prev`        |
| Insertion       | Insert at any position      | Adjust 4 pointers            |
| Deletion        | Delete node by key          | Re-link both directions      |
| Reverse         | Swap next and prev          | Like SLL but 2-way           |
| Memory tradeoff | Why use DLL?                | Fast deletion but more space |
"""




# 💡 Real-world Uses of Doubly Linked List

"""Browser History (Back & Forward)
Music Playlist (next/previous song)
Undo/Redo (Editor)
LRU Cache Implementation"""