# Basic 

def greet():
    print("helo")

greet()


# function wih parameters
def A(name , age):
    print(f"heelo my name {name} and my age is {age}")

A("ram", 23)



# Default parameter value
def power(base , exponent=2):
    return base ** exponent

print("power of 3 with 2 is :- ",power(3))  # returns 9
print(power(2 , 3))


# keyword arguments
def intro(name , age ):
    print(f"my name is {name} and my age is {age}")

intro(age=25 , name="shyam")
intro("hari" , age=30)



# ✅ Variable-Length Arguments (*args)
def add_all(*args):
    return sum(args)

print("sum is :- ",add_all(1, 2, 3, 4, 5))  # returns 15



# ✅ Keyword Variable Arguments (**kwargs)
def profile(**kwargs):
    for key , value in kwargs.items():
        print(f"{key} : {value}")

profile(name="ram" , age=23 , city="kathmandu")



# ✅ Lambda Function (Anonymous Function)
square = lambda x: x ** 2
print("square of 5 is :- ",square(5))  # returns 25


# 🔹 7️⃣ Quick Notes
# | Concept   | Description                             | Example                                |
# | --------- | --------------------------------------- | -------------------------------------- |
# | *args     | Variable number of positional arguments | `def func(*args):`                     |
# | **kwargs  | Variable number of keyword arguments    | `def func(**kwargs):`                  |
# | return    | Sends output from function              | `return value`                         |
# | lambda    | Small, one-line anonymous function      | `lambda x: x+1`                        |
# | docstring | Function description                    | `"""This function adds two numbers"""` |
