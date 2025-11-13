#  creating a list 
fruits = ["apple", "banana", "cherry"]
number = [1, 2, 3, 4, 5]
mixed = [1 , "Mohit Singh Chouhan" , 6.7 , 21]


# Accessing items in a list 
print(fruits[0])
print(fruits[2])


# modifying items 
fruits[1] = "blueberry"
print(fruits)

# adding the item 
# append : at the end 
fruits.append("orange")
print(fruits)

# insert : at particular position 
fruits.insert(0,"mango")
print(fruits)

# removing items
# popped item will be removed from the list
popped_item = fruits.pop()
print("Popped Item:", popped_item)
print(fruits)

# remove : removed by value
fruits.remove("blueberry")
print(fruits)

# Iteration through list 
for i in fruits:
    print(i)


# list slicing 
print(fruits[0:2])
print(fruits[::-1])

# list slicing mtlb uska kuch hissa nikalna 
# jese 

# list[start : stop : step]

print(fruits[1::-1])


# 7️⃣ List Methods (Cheat Sheet)
# | Method             | Description                              |
# | ------------------ | ---------------------------------------- |
# | `append(x)`        | Adds element to end                      |
# | `insert(i, x)`     | Inserts at index i                       |
# | `remove(x)`        | Removes element x                        |
# | `pop(i)`           | Removes element at index (default: last) |
# | `sort()`           | Sorts list                               |
# | `reverse()`        | Reverses list                            |
# | `count(x)`         | Counts how many times x appears          |
# | `index(x)`         | Finds index of first x                   |
# | `extend(iterable)` | Adds multiple items                      |



number = [22 ,3 , 1 , 55 , 34 ]
number.sort()
print(number)
number.reverse()
print(number)

