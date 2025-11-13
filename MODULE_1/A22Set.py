# 1️⃣ What is a Set?

# A Set in Python is an unordered collection of unique elements.
# It means —
# It doesn’t allow duplicate values,
# It doesn’t maintain order like a list,
# And it is mutable (we can add or remove elements).

# my_set = {1, 2, 3, 4}

# 2️⃣ Why we use Set?

# We use sets when we need to store unique data or perform mathematical operations like:
# Union (combine elements)
# Intersection (common elements)
# Difference (elements in one but not the other)

# 3️⃣ Importance of Set

# ✅ Removes duplicates automatically
# ✅ Provides fast membership testing (in operator)
# ✅ Supports mathematical set operations easily
# ✅ Useful in data cleaning & analytics (for example: finding unique user IDs)



# Creating a set
fruits = {"apple", "banana", "cherry"}
print(fruits)

# Adding elements
fruits.add("orange")
print(fruits)

# Removing elements
fruits.remove("banana")
print(fruits)

# Checking membership
print("apple" in fruits)

# Length of set
print(len(fruits))



# 7️⃣ Common Set Methods
# | Method                   | Description                          | Example           | Output              |
# | ------------------------ | ------------------------------------ | ----------------- | ------------------- |
# | `add()`                  | Add an element                       | s.add(5)          | Adds 5              |
# | `remove()`               | Remove element (error if not found)  | s.remove(2)       | Removes 2           |
# | `discard()`              | Remove element (no error if missing) | s.discard(9)      | Safe remove         |
# | `clear()`                | Remove all elements                  | s.clear()         | Empty set           |
# | `copy()`                 | Copy a set                           | s.copy()          | Clone               |
# | `union()`                | Combine sets                         | a.union(b)        | All unique elements |
# | `intersection()`         | Common elements                      | a.intersection(b) | Shared              |
# | `difference()`           | Elements in a not in b               | a.difference(b)   | Unique to a         |
# | `symmetric_difference()` | Elements not common                  | a^b               | Non-overlapping     |





# 8️⃣ Code Example – Set Operations
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

print(A | B)  # Union → {1, 2, 3, 4, 5, 6}
print(A & B)  # Intersection → {3, 4}
print(A - B)  # Difference → {1, 2}
print(A ^ B)  # Symmetric Difference → {1, 2, 5, 6}
