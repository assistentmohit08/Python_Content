# 1️⃣ What is a Dictionary?

# A Dictionary in Python is a collection of key-value pairs.
# Each key is unique, and every key is linked to a specific value



# 2️⃣ Why We Use Dictionary

# We use dictionaries when we want to store data with labels instead of using numeric indexes.
# For example, in a list, you access data by index students[0],
# but in a dictionary, you can access it by a meaningful name like student["name"].



# 3️⃣ Importance of Dictionary

# ✅ Stores data in key-value format — easy to read and understand
# ✅ Fast lookup (constant time O(1) access)
# ✅ Perfect for representing structured data (like JSON)
# ✅ Useful in APIs, Machine Learning (mapping IDs to names), etc.



# Real-Life Example:
# Student record, employee details, or configuration settings in any app.


# Creating a dictionary
student ={
    "name": "Alice",
    "age": 20,
    "courses": {"Math":20, "Science":30}
}

# accessing 
print(student)
print(student["name"])
print(student.get("age"))
print(student["courses"]["Math"])

student["class"]=12
print(student)

# Removing an item
student.pop("courses")
print(student)




# Iterating through dictionary
for key, value in student.items():
    print(key, ":", value)


# Common Dictionary Methods
# | Method     | Description              | Example                      | Output             |
# | ---------- | ------------------------ | ---------------------------- | ------------------ |
# | `keys()`   | Returns all keys         | d.keys()                     | dict_keys([...])   |
# | `values()` | Returns all values       | d.values()                   | dict_values([...]) |
# | `items()`  | Returns key-value pairs  | d.items()                    | dict_items([...])  |
# | `get(key)` | Returns value safely     | d.get("name")                | "Mohit"            |
# | `pop(key)` | Removes a key            | d.pop("age")                 | Removes "age"      |
# | `update()` | Update with another dict | d.update({"city": "Indore"}) | Adds/Updates       |
# | `clear()`  | Clears all items         | d.clear()                    | Empty dict `{}`    |
# | `copy()`   | Returns copy of dict     | d.copy()                     | Clone              |
