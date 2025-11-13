# 🧠 Part 1: Searching in a Linked List
"""🎯 Goal:

To check whether a specific value exists in the linked list.

🎯 Goal:

To check whether a specific value exists in the linked list.
"""


class Node:
    def __init__(self , data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def insert_at_end(self , data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current=current.next
        current.next = new_node

    def display(self):
        curr = self.head
        while curr:
            print(curr.data , end=" -> ")
            curr = curr.next
        print("None")

    def search(self , key):
        current = self.head
        position = 0
        while current:
            if current.data == key:
                print(f"Value {key} found at index {position}")
                return True
            current = current.next
            position += 1
        print(f"Value {key} not found in the list ")
        return False
    
    def reverse_iterative(self):
        prev = None
        curr = self.head
        while curr:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node
        self.head = prev

    


    
ll = LinkedList()
ll.insert_at_end(10)
ll.insert_at_end(20)
ll.insert_at_end(30)
ll.display()
ll.search(20)
ll.reverse_iterative()
ll.display()
