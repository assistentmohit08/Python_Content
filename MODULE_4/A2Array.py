# 🔹 1. What is an Array?
"""An array is a collection of elements (usually of the same data type) stored in contiguous memory locations.
It helps us store multiple values under a single variable name.

Array एक container की तरह है जहाँ हम एक ही type के बहुत सारे data (जैसे numbers) को एक साथ रखते हैं।
हर element का एक index होता है (0 से शुरू)।
"""

# Example:
"""arr = [10, 20, 30, 40, 50]

| Index | 0  | 1  | 2  | 3  | 4  |
| ----- | -- | -- | -- | -- | -- |
| Value | 10 | 20 | 30 | 40 | 50 |
"""



# 🔹 2. Traversal (Access each element)
"""Traversal means visiting each element once.

raversal का मतलब है array के हर element को एक-एक करके access करना।"""



# 
"""
arr =[1 , 2 , 3 , 4 , 5]
for i in range(len(arr)):
print(f"index of {i} -> value is {arr[i]}")
"""



# 🔹 3. Insertion
"""Add a new element at a specific index.
In arrays, inserting at a random position means shifting all the next elements to the right.
गर हम बीच में कुछ डालना चाहें तो बाकी elements को एक step आगे करना पड़ता है।"""

# 

"""arr = [1 , 2 , 3 , 4]
arr.insert(0 , 10)
print(arr)"""


# 🔹 4. Deletion.
"""Remove an element at a given index or by value."""

# arr = [1 , 2 , 33 , 4 , 5]
# del arr[2]
# print(arr)




# practice 
arr = [5 , 10 , 15 , 20 , 25]
print(arr)
arr.insert(2,12)
print(arr)
del arr[4]
print(arr)