# 🔹 1. What is a Circular Linked List?

"""A Circular Linked List (CLL) is just like a singly or doubly linked list — but with one twist:

The last node points back to the first node instead of None.

So the list becomes circular, meaning you can loop through it indefinitely."""





# 🧠 Visualization (Singly Circular Linked List)
"""
head → [10] → [20] → [30] → [40]
             ↑               ↓
             ←–––––––––––––––
👉 Here,

The last node’s next pointer points to the head.
There is no NULL or None at the end.
"""





# 🔹 2. Difference Between SLL, DLL, and CLL
"""| Feature   | SLL             | DLL                 | CLL                               |
| --------- | --------------- | ------------------- | --------------------------------- |
| Direction | Forward         | Forward + Backward  | Forward / Both                    |
| End node  | `None`          | `None`              | Points to `head`                  |
| Traversal | Finite          | Finite              | Infinite if not stopped           |
| Memory    | 1 pointer       | 2 pointers          | 1 or 2 pointers (depends on type) |
| Use Cases | Basic traversal | Undo/Redo, Playlist | Round-Robin scheduling            |
"""





# 🔹 3. Types of Circular Linked Lists
"""
(a) Singly Circular Linked List

Each node has one pointer (next) that links back to the head.

[1] → [2] → [3] → [4] ↘
            ↑___________|

(b) Doubly Circular Linked List

Each node has both next and prev, and the last node connects to the head both ways.

[1] ⇄ [2] ⇄ [3] ⇄ [4]
 ↑_________________↓
"""





# 🔹 4. Implementing a Singly Circular Linked List (Python)

# ===============================================
# 🚀 CIRCULAR LINKED LIST IMPLEMENTATION IN PYTHON
# ===============================================

# Node Class
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# Circular Linked List Class
class CircularLinkedList:
    def __init__(self):
        self.head = None


    # -----------------------------
    # 🟢 Insert at Beginning
    # -----------------------------
    def insert_at_begin(self, data):
        new_node = Node(data)
        temp = self.head

        # If list is empty
        if self.head is None:
            new_node.next = new_node
            self.head = new_node
            return

        # Otherwise, find the last node
        while temp.next != self.head:
            temp = temp.next

        temp.next = new_node
        new_node.next = self.head
        self.head = new_node


    # -----------------------------
    # 🟢 Insert at End
    # -----------------------------
    def insert_at_end(self, data):
        new_node = Node(data)

        # Empty list
        if not self.head:
            new_node.next = new_node
            self.head = new_node
            return

        temp = self.head
        while temp.next != self.head:
            temp = temp.next
        temp.next = new_node
        new_node.next = self.head


    # -----------------------------
    # 🟢 Insert After a Given Value
    # -----------------------------
    def insert_after(self, key, data):
        if not self.head:
            print("List is empty!")
            return

        curr = self.head
        while True:
            if curr.data == key:
                new_node = Node(data)
                new_node.next = curr.next
                curr.next = new_node
                return
            curr = curr.next
            if curr == self.head:
                break
        print(f"Node with data {key} not found.")


    # -----------------------------
    # 🔴 Delete a Node by Value
    # -----------------------------
    def delete_node(self, key):
        if self.head is None:
            print("List is empty!")
            return

        curr = self.head
        prev = None

        # Case 1: Head node is the key
        if curr.data == key:
            # If only one node
            if curr.next == self.head:
                self.head = None
                return

            # Find the last node
            temp = self.head
            while temp.next != self.head:
                temp = temp.next

            temp.next = curr.next
            self.head = curr.next
            return

        # Case 2: Key somewhere else
        while curr.next != self.head and curr.data != key:
            prev = curr
            curr = curr.next

        if curr.data == key:
            prev.next = curr.next
        else:
            print(f"Node with data {key} not found.")


    # -----------------------------
    # 🔍 Search for a Node
    # -----------------------------
    def search(self, key):
        if not self.head:
            return False

        curr = self.head
        while True:
            if curr.data == key:
                return True
            curr = curr.next
            if curr == self.head:
                break
        return False


    # -----------------------------
    # 🔢 Count Nodes
    # -----------------------------
    def count_nodes(self):
        if not self.head:
            return 0

        count = 0
        curr = self.head
        while True:
            count += 1
            curr = curr.next
            if curr == self.head:
                break
        return count


    # -----------------------------
    # 📋 Print the List
    # -----------------------------
    def print_list(self):
        if not self.head:
            print("List is empty!")
            return

        curr = self.head
        while True:
            print(curr.data, end=" -> ")
            curr = curr.next
            if curr == self.head:
                break
        print("(Back to Head)")


# ===============================================
# ⚙️ DRIVER CODE (TESTING)
# ===============================================

if __name__ == "__main__":
    cll = CircularLinkedList()

    # Insert elements
    cll.insert_at_end(10)
    cll.insert_at_end(20)
    cll.insert_at_end(30)
    cll.insert_at_begin(5)
    cll.insert_after(20, 25)

    print("🔹 Circular Linked List:")
    cll.print_list()

    print("\n🔹 Total Nodes:", cll.count_nodes())

    print("\n🔹 Searching 25:", cll.search(25))
    print("🔹 Searching 100:", cll.search(100))

    print("\n🔹 Deleting 10...")
    cll.delete_node(10)
    cll.print_list()

    print("\n🔹 Deleting Head (5)...")
    cll.delete_node(5)
    cll.print_list()

    print("\n🔹 Deleting 30...")
    cll.delete_node(30)
    cll.print_list()

    print("\n🔹 Final Node Count:", cll.count_nodes())
