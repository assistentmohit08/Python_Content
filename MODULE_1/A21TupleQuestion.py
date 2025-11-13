# 🧩 Question 1️⃣: Create a tuple of 5 numbers and find their sum and average.
# Tuple = ordered, immutable collection of items.
# You can’t change it, but you can access and calculate using built-in functions like sum() and len().
# we use it
# To store fixed data that should not change — like marks, coordinates, etc.


num = (1 , 2 , 3, 4, 5)
total = sum(num)
print(total)
avg = total / len(num)
print("average is : " , avg)




# 🧩 Question 2️⃣: Write a program to swap two tuples.
# Swapping means interchanging values between two variables.

a = (1, 2, 3)
b = (4, 5, 6)
a , b = b , a
print(a,"\n",b)




# Question 3️⃣: Find max and min elements from a numeric tuple
print("Max :", max(a))




# 🧩 Question 4️⃣: Convert a list to a tuple and vice versa.
l = [ 1 , 2 ,3 ]
t = tuple(l)
print(type(t),"\n and value is \n " , t)




# 🧩 Question 5️⃣: Check if an element exists in a tuple or not.
elements = (10, 20, 30, 40, 50)
if 30 in elements:
    print("Exists")
else:
    print("Not Exists")

    
    
    
# 🧩 Question 6️⃣: Concatenate two tuples and remove duplicates.
t1 = (1, 2, 3, 4)
t2 = (3, 4, 5, 6)
combined = t1 + t2
unique = tuple(set(combined))
print("After removing duplicates: ", unique)




# 🧩 Question 7️⃣: Create a tuple with 3 nested tuples and access the second element of the second tuple.
nested = ((1, 2), (3, 4), (5, 6))
print(nested)
print(nested[1][1])