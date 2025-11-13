# 💡 What it does:
"""
map() applies a function to every element in an iterable (like list, tuple) and returns a new iterable (usually converted to list).

ap() हर एक item पर एक function लगाता है और एक नई list लौटाता है।
जैसे – “हर student को marks में +5 bonus देना।

Syntax : 
map(function, iterable)

”"""


# 1 : square number 

number = [1 , 2 , 3 , 4]
squares = list(map(lambda x : x ** 2 , number))
print(squares)

# map() applied the lambda function x**2 to each number.



# ADD 10% tax to every item price

price = [100 , 200 , 300]
newP = list(map(lambda x: x * 1.10,price))
print(newP)