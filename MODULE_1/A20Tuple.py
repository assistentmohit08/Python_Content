# A tuple in Python is an ordered collection of elements, just like a list,
# but the key difference is — tuples are immutable (you cannot change them after creation).

# Tuples are written using parentheses () instead of square brackets [].


# Why We Use Tuples?
# When you want to store data that should not be modified.
# They are faster than lists (important in large datasets).
# Useful for fixed data, like coordinates, configuration, or database records.


# 3️⃣ Importance of Tuples
# | Benefit               | Explanation                     |
# | --------------------- | ------------------------------- |
# | 🔒 **Immutability**   | Prevents accidental data change |
# | ⚡ **Performance**     | Faster memory access than lists |
# | 🧩 **Hashable**       | Can be used as dictionary keys  |
# | 🧠 **Data Integrity** | Ensures values remain constant  |


# 4️⃣ Proper Intuition
# Think of a tuple like a locked box 🔒 —
# You can see what’s inside (read values), but you can’t change the contents.




# creating a tuple 
fruits = ("apple" , "banana" , "cherry")
number = (1, 2, 3)

# single element tuple
single = (1 , )
print(type(single))  # <class 'tuple'>

print()
# Accessing items in a tuple
print(fruits[0])
print(fruits[2])


# slicing 
print(fruits[0:2])

print()
# Iterating through a tuple
for fruit in fruits:
    print(fruit)

print()

# concatenation 
combined = fruits + number
print("Combined Tuple:", combined)

print()

# count and index methods
print("Count of 'apple':", fruits.count("apple"))
print("Index of 'banana':", fruits.index("banana"))

# Note: You cannot modify a tuple (no append, remove, etc.)

# 6️⃣ Step-by-Step Tracing (Line by Line)
# | Step | Code                                     | Output        | Explanation (Eng + Hindi)             |
# | ---- | ---------------------------------------- | ------------- | ------------------------------------- |
# | 1    | `fruits = ("apple", "banana", "cherry")` | Creates tuple | Creates ordered, immutable collection |
# | 2    | `fruits[0]`                              | apple         | Access first element                  |
# | 3    | `fruits[-1]`                             | cherry        | Access last element                   |
# | 4    | `numbers[1:3]`                           | (20, 30)      | Slice from index 1 to 2               |
# | 5    | `fruits.count("apple")`                  | 1             | Counts occurrences                    |
# | 6    | `fruits.index("banana")`                 | 1             | Finds index position                  |


# 7️⃣ Tuple Operations
# | Operation     | Example             | Output        |
# | ------------- | ------------------- | ------------- |
# | Length        | `len(fruits)`       | 3             |
# | Concatenation | `t1 + t2`           | Joins tuples  |
# | Repetition    | `t1 * 2`            | Repeats tuple |
# | Membership    | `'apple' in fruits` | True          |
# | Iteration     | `for x in fruits`   | Loops through |


# | Point      | Summary                               |
# | ---------- | ------------------------------------- |
# | Definition | Ordered, immutable collection         |
# | Syntax     | Parentheses `()`                      |
# | Access     | Index-based                           |
# | Change     | Not allowed                           |
# | Key Use    | Fixed data storage, faster operations |
