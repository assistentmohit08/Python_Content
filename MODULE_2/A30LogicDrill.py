# 🌱 1. Lambda Function (Anonymous Function)

"""A lambda function is a small, anonymous (nameless) function in Python.
You use it when you need a one-line short function for quick operations.
    
🔍 Syntax:
lambda arguments : expression

🧠 It automatically returns the value of the expression — no need to use return."""


# ✅ Example 1: Normal Function vs Lambda/
"""def add (x , y):
    return x + y
add_lambda = lambda x , y : x + y

print(add(2 , 3))
print(add_lambda(2 , 22))"""





# 🧩 Use-case:

# Lambda is often used with map(), filter(), and reduce().




# 🚀 2. map() Function
# map() applies a given function to each element of an iterable (like a list).

"""
num = [ 1 , 2 , 3 , 4 , 5]
square = list(map(lambda x : x ** 2,num))
print(square)
"""

"""map() = Apply function on every element.
Like a filter machine in a factory, applying the same process to every item."""

# convert name to uppercase :


"""names =["mohit" , "payal" , "radhe-krishna "]
names_upper = list(map(lambda x : x.upper(),names))
print("upper letter name is :- " , names_upper)"""





# 🌊 3. filter() Function
"""filter() selects elements based on a condition.
It filters out elements that don’t meet the condition."""


num = [ 1 , 2 , 3 , 4 , 5 , 6 ]
even = list(filter(lambda x : x % 2 == 0,num))
print("Even number is :- ", even)





# ⚡ 4. reduce() Function
"""reduce() applies a function cumulatively to items in a sequence — reducing it to a single value.

🔹 Comes from functools module."""

"""from functools import reduce

nums = [1, 2, 3, 4, 5]
total = reduce(lambda x, y: x + y, nums)
print(total)
"""