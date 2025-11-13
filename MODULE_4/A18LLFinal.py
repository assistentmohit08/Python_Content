# 🔹 What is a Linked List?

"""A Linked List is a linear data structure in which elements (called nodes) are connected using pointers rather than stored in contiguous memory like arrays.

Each Node has:

data — stores the value.

next — stores the address/reference of the next node.

👉 Think of it like a chain of boxes, where each box points to the next.

head -> [data|next] -> [data|next] -> [data|None]

"""



# 🔹 Types of Linked Lists
"""| Type                     | Description                                | Key Difference                 |
| ------------------------ | ------------------------------------------ | ------------------------------ |
| **Singly Linked List**   | Each node points to next node              | Only `next` pointer            |
| **Doubly Linked List**   | Each node points to both next and previous | Has `next` and `prev` pointers |
| **Circular Linked List** | Last node points back to head              | No `None` — circular loop      |
"""





# 🟢 1️⃣ Create a Linked List & Print Elements
# Concept: Basics of Node creation and traversal.


# Node class represent each element 
class Node:
    def __init__(self , data):
        self.data = data #store value 
        self.next = None # pointer to next node
    
class LL:
    def __init__(self):
        self.head = None
    
    # method to add node at the end 
    def append(self , data):
        new_node = Node(data)
        # if list is empty , make new node as head 
        if self.head is None:
            self.head = new_node
            return
        # otherwise traverse to the last node 
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = new_node
    
    # print all nodes  
    def print_list(self):
        curr = self.head
        while curr:
            print(curr.data , end=" -> ")
            curr = curr.next
        print("None")
    
    # find middle 
    def find_middle(self):
        slow = self.head
        fast = self.head
        while fast and fast.next:
            slow = slow.next 
            fast = fast.next.next 
        return slow.data

    
# test

ll = LL()
ll.append(10)
ll.append(20)
ll.append(30)
ll.print_list()
print("middile",ll.find_middle())
    
# 🟢 2️⃣ Insert Node at Beginning, End, and Specific Positionclass LinkedList:
"""    def __init__(self):
        self.head = None

    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = new_node

    def insert_at_position(self, pos, data):
        # position = index (0-based)
        new_node = Node(data)
        if pos == 0:
            new_node.next = self.head
            self.head = new_node
            return
        curr = self.head
        for _ in range(pos - 1):
            if curr is None:
                raise Exception("Position out of range")
            curr = curr.next
        new_node.next = curr.next
        curr.next = new_node
"""







# 🟡 3️⃣ Reverse a Linked List (Iterative + Recursive)
# ✅ Iterative Way

"""def reverse_iterative(self):
    prev = None
    curr = self.head

    while curr:
        next_node = curr.next #store next
        curr.next = prev #reverse the link
        prev = curr # move prev forward 
        curr = next_node #move curr forward 
    self.head = prev
"""

# ✅ Recursive Way

"""def reverse_recursive(self, node):
    if node is None or node.next is None:
        self.head = node
        return node
    new_head = self.reverse_recursive(node.next)
    node.next.next = node
    node.next = None
    return new_head
"""




# 🟡 4️⃣ Detect Loop using Floyd’s Cycle Algorithm (Tortoise-Hare)
"""def detect_loop(self):
    slow = self.head
    fast = self.head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next 
        if slow == fast:
            return True
    return False
"""





# 🟡 5️⃣ Find Middle of Linked List
"""def find_middle(self):
    slow = self.head
    fast = self.head
    while fast and fast.next:
        slow = slow.next 
        fast = fast.next.next 
    return slow.data
"""





# 🔵 6️⃣ Merge Two Sorted Linked Lists

"""def merge_sort(l1 , l2):
    dummy = Node(0)
    tail = dummy
    while l1 and l2:
        if l1.data < l2.data:
            tail.next = l1
            l1 = l1.next 
        else:
            tail.next = l2
            l2 = l2.next 
        tail = tail.next 
    tail.next = l1 or l2
    return dummy.next
"""





# 💬 PART 3 — Interview Questions (with Answers)
"""| Question                                            | Answer                                                                                                  |
| --------------------------------------------------- | ------------------------------------------------------------------------------------------------------- |
| **Why use linked list over array?**                 | Arrays need contiguous memory and have fixed size. Linked lists are dynamic and can grow/shrink easily. |
| **Time complexity for insertion/deletion?**         | Linked List = O(1) (if node known), Array = O(n) (shifting needed).                                     |
| **Difference between singly & doubly linked list?** | Singly → one direction; Doubly → two directions (`next` & `prev`).                                      |
| **How to detect a loop?**                           | Use Floyd’s Cycle Detection (two pointers — slow and fast).                                             |
| **What is Floyd’s algorithm?**                      | Move slow by 1, fast by 2. If they ever meet → loop exists.                                             |
| **Find intersection point of two linked lists.**    | Find lengths, move longer list by difference, then traverse both until they meet.                       |
| **Can we reverse a linked list without recursion?** | Yes, by using iterative two-pointer method (prev, curr).                                                |
| **Real-world examples?**                            | Browser history, music playlist, undo-redo operations, memory management, hash chaining.                |
"""





# 
# 
# 
# 
# 
# ================================================================
# 🧩 LINKED LIST MASTER CLASS — Learn Everything Step by Step
# ================================================================

# Node class represents each element in the Linked List
class Node:
    def __init__(self, data):
        self.data = data      # stores the value
        self.next = None      # pointer to next node (None by default)


# LinkedList class — handles operations like insert, delete, reverse, etc.
class LinkedList:
    def __init__(self):
        self.head = None

    # ================================================================
    # 🟢 1️⃣ CREATE A LINKED LIST & PRINT ELEMENTS
    # ================================================================
    def append(self, data):
        """Insert a node at the END of the list"""
        new_node = Node(data)

        # If list is empty → new node becomes head
        if self.head is None:
            self.head = new_node
            return

        # Else traverse till the last node
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = new_node

    def print_list(self):
        """Display all elements of the list"""
        curr = self.head
        while curr:
            print(curr.data, end=" -> ")
            curr = curr.next
        print("None")

    # ================================================================
    # 🟢 2️⃣ INSERT NODE AT BEGINNING, END, OR SPECIFIC POSITION
    # ================================================================
    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head  # point to old head
        self.head = new_node       # update head

    def insert_at_end(self, data):
        self.append(data)  # reuse append function

    def insert_at_position(self, pos, data):
        """Insert node at given position (0-based index)"""
        new_node = Node(data)
        if pos == 0:
            self.insert_at_beginning(data)
            return

        curr = self.head
        for _ in range(pos - 1):
            if curr is None:
                raise Exception("Position out of range")
            curr = curr.next

        new_node.next = curr.next
        curr.next = new_node

    # ================================================================
    # 🟡 3️⃣ REVERSE LINKED LIST (ITERATIVE + RECURSIVE)
    # ================================================================
    def reverse_iterative(self):
        """Reverse the linked list using iterative two-pointer technique"""
        prev = None
        curr = self.head

        while curr:
            next_node = curr.next   # store next node
            curr.next = prev        # reverse the pointer
            prev = curr             # move prev one step
            curr = next_node        # move curr forward

        self.head = prev  # new head is the last node

    def reverse_recursive(self, node):
        """Reverse linked list recursively"""
        if node is None or node.next is None:
            self.head = node
            return node

        new_head = self.reverse_recursive(node.next)
        node.next.next = node
        node.next = None
        return new_head

    # ================================================================
    # 🟡 4️⃣ DETECT LOOP USING FLOYD'S CYCLE DETECTION ALGORITHM
    # ================================================================
    def detect_loop(self):
        slow = self.head
        fast = self.head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                return True
        return False

    # ================================================================
    # 🟡 5️⃣ FIND MIDDLE NODE (FAST–SLOW POINTER)
    # ================================================================
    def find_middle(self):
        slow = self.head
        fast = self.head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow.data if slow else None

    # ================================================================
    # 🔵 6️⃣ REMOVE Nth NODE FROM END (TWO-POINTER)
    # ================================================================
    def remove_nth_from_end(self, n):
        dummy = Node(0)
        dummy.next = self.head
        first = second = dummy

        # Move first pointer ahead by n+1
        for _ in range(n + 1):
            if first is None:
                return
            first = first.next

        # Move both pointers till first reaches end
        while first:
            first = first.next
            second = second.next

        # Delete nth node
        second.next = second.next.next
        self.head = dummy.next

    # ================================================================
    # 🔵 7️⃣ MERGE TWO SORTED LINKED LISTS
    # ================================================================
    @staticmethod
    def merge_sorted(l1, l2):
        dummy = Node(0)
        tail = dummy

        while l1 and l2:
            if l1.data < l2.data:
                tail.next = l1
                l1 = l1.next
            else:
                tail.next = l2
                l2 = l2.next
            tail = tail.next

        tail.next = l1 or l2
        return dummy.next

    # ================================================================
    # 🔵 8️⃣ ADD TWO NUMBERS REPRESENTED BY LINKED LISTS
    # ================================================================
    @staticmethod
    def add_two_numbers(l1, l2):
        dummy = Node(0)
        curr = dummy
        carry = 0

        while l1 or l2 or carry:
            v1 = l1.data if l1 else 0
            v2 = l2.data if l2 else 0
            total = v1 + v2 + carry

            carry = total // 10
            curr.next = Node(total % 10)
            curr = curr.next

            if l1: l1 = l1.next
            if l2: l2 = l2.next

        return dummy.next


# ================================================================
# 🧪 DEMONSTRATION SECTION — RUN EACH OPERATION
# ================================================================
if __name__ == "__main__":
    print("\n🧩 CREATE & DISPLAY LINKED LIST")
    ll = LinkedList()
    ll.append(10)
    ll.append(20)
    ll.append(30)
    ll.print_list()  # 10 -> 20 -> 30 -> None

    print("\n🧩 INSERT OPERATIONS")
    ll.insert_at_beginning(5)
    ll.insert_at_end(40)
    ll.insert_at_position(2, 15)
    ll.print_list()  # 5 -> 10 -> 15 -> 20 -> 30 -> 40 -> None

    print("\n🧩 REVERSE ITERATIVE")
    ll.reverse_iterative()
    ll.print_list()

    print("\n🧩 FIND MIDDLE NODE")
    print("Middle Node:", ll.find_middle())

    print("\n🧩 REMOVE 2nd NODE FROM END")
    ll.remove_nth_from_end(2)
    ll.print_list()


"""| Question                                   | Answer                                                                       |
| ------------------------------------------ | ---------------------------------------------------------------------------- |
| **Why use Linked List over Array?**        | Dynamic memory allocation, easier insertion/deletion (O(1) vs O(n)).         |
| **Time Complexity (Insert/Delete/Search)** | Insertion = O(1) (known node), Deletion = O(1), Search = O(n).               |
| **Singly vs Doubly Linked List?**          | Singly = only next; Doubly = next + prev (easier backward traversal).        |
| **Floyd’s Cycle Detection (Logic)?**       | Two pointers — slow moves 1 step, fast moves 2; if they meet → loop.         |
| **Intersection of Two Linked Lists?**      | Find length diff, move longer list ahead by diff, then compare step-by-step. |
| **Reverse without Recursion?**             | Yes → iterative approach using 2 pointers (prev, curr).                      |
| **Real-world Uses?**                       | Undo/redo, playlist queues, hash chains, memory management.                  |
"""