# ================================================
# 💡 LINKED LIST FULL EXPLANATION CODE (Python)
# ================================================

# A node in a linked list has two parts:
# 1. data  → stores value
# 2. next  → stores reference (address) of next node
class Node:
    def __init__(self, data):
        self.data = data      # store value
        self.next = None      # initially, it points to nothing


# ================================================
# LINKED LIST CLASS → Manages all nodes together
# ================================================
class LinkedList:
    def __init__(self):
        self.head = None  # initially the list is empty

    # -----------------------------
    # 1️⃣ INSERT AT BEGINNING
    # -----------------------------
    def insert_at_beginning(self, data):
        # create new node
        new_node = Node(data)
        # new node points to current head
        new_node.next = self.head
        # now new_node becomes head
        self.head = new_node

    # -----------------------------
    # 2️⃣ INSERT AT END
    # -----------------------------
    def insert_at_end(self, data):
        new_node = Node(data)
        # if list is empty → head becomes new node
        if not self.head:
            self.head = new_node
            return
        # otherwise traverse till last node
        temp = self.head
        while temp.next:
            temp = temp.next
        # last node's next now points to new node
        temp.next = new_node

    # -----------------------------
    # 3️⃣ INSERT AT SPECIFIC POSITION
    # -----------------------------
    def insert_at_position(self, pos, data):
        # pos = 0 means insert at beginning
        if pos == 0:
            self.insert_at_beginning(data)
            return
        new_node = Node(data)
        temp = self.head
        count = 0
        # traverse to node just before the given position
        while temp and count < pos - 1:
            temp = temp.next
            count += 1
        # if position out of range
        if not temp:
            print("❌ Position out of range")
            return
        # link new node
        new_node.next = temp.next
        temp.next = new_node

    # -----------------------------
    # 4️⃣ DELETE A NODE BY VALUE
    # -----------------------------
    def delete_node(self, key):
        temp = self.head

        # if head node holds the key
        if temp and temp.data == key:
            self.head = temp.next
            temp = None
            return

        # otherwise find the node to delete
        prev = None
        while temp and temp.data != key:
            prev = temp
            temp = temp.next

        # if not found
        if not temp:
            print("❌ Node not found")
            return

        # unlink the node from linked list
        prev.next = temp.next
        temp = None

    # -----------------------------
    # 5️⃣ REVERSE LINKED LIST (Iterative)
    # -----------------------------
    def reverse(self):
        prev = None
        curr = self.head

        # move through the list and reverse links
        while curr:
            next_node = curr.next     # save next node
            curr.next = prev          # reverse current link
            prev = curr               # move prev to current
            curr = next_node          # move to next node

        # update head to new first node
        self.head = prev

    # -----------------------------
    # 6️⃣ FIND MIDDLE ELEMENT
    # -----------------------------
    def find_middle(self):
        slow = fast = self.head
        # fast moves 2 steps, slow moves 1 step
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow.data if slow else None

    # -----------------------------
    # 7️⃣ DETECT LOOP (Floyd’s Algorithm)
    # -----------------------------
    def detect_loop(self):
        slow = fast = self.head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            # if they meet → loop exists
            if slow == fast:
                return True
        return False

    # -----------------------------
    # 8️⃣ DISPLAY LINKED LIST
    # -----------------------------
    def display(self):
        temp = self.head
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")  # end of list indicator


# ================================================
# 🔹 DRIVER CODE — Let’s use all operations step-by-step
# ================================================
if __name__ == "__main__":
    ll = LinkedList()

    print("\n--- INSERTING AT END ---")
    ll.insert_at_end(10)
    ll.insert_at_end(20)
    ll.insert_at_end(30)
    ll.display()  # 10 -> 20 -> 30 -> None

    print("\n--- INSERTING AT BEGINNING ---")
    ll.insert_at_beginning(5)
    ll.display()  # 5 -> 10 -> 20 -> 30 -> None

    print("\n--- INSERTING AT POSITION 2 ---")
    ll.insert_at_position(2, 15)
    ll.display()  # 5 -> 10 -> 15 -> 20 -> 30 -> None

    print("\n--- DELETING NODE 20 ---")
    ll.delete_node(20)
    ll.display()  # 5 -> 10 -> 15 -> 30 -> None

    print("\n--- REVERSING LINKED LIST ---")
    ll.reverse()
    ll.display()  # 30 -> 15 -> 10 -> 5 -> None

    print("\n--- FINDING MIDDLE ELEMENT ---")
    print("Middle:", ll.find_middle())  # 10

    print("\n--- DETECTING LOOP ---")
    print("Loop Present:", ll.detect_loop())  # False (no loop)




# 🔍 What This Code Demonstrates
"""| Function                | Concept                 | Explanation                     |
| ----------------------- | ----------------------- | ------------------------------- |
| `insert_at_beginning()` | Pointer redirection     | New node points to old head     |
| `insert_at_end()`       | Traversal               | Move till `next == None`        |
| `insert_at_position()`  | Pointer insertion       | Link new node between two nodes |
| `delete_node()`         | Deletion logic          | Skip the node by changing links |
| `reverse()`             | Two-pointer technique   | Reverses all next pointers      |
| `find_middle()`         | Fast & slow pointer     | Finds middle node efficiently   |
| `detect_loop()`         | Floyd’s Cycle Detection | Detects circular connection     |
| `display()`             | Traversal               | Prints all nodes                |
"""