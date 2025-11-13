# task 1: Function to calculate factorial of a number

# 1️⃣ What is the concept?
# Factorial means the product of all positive integers up to a given number.
# Example:
# 5!=5×4×3×2×1=120

# 2️⃣ Why we use it?

# Used in mathematics, probability, and combinatorics (like permutations & combinations).

# 3️⃣ Importance

# Helps build understanding of recursion and loops in functions.

# 4️⃣ Intuition

# Multiply every number from 1 to n step-by-step.

def factorial(n):
    fact = 1
    for i in range(1 , n + 1):
         fact *= i
    return fact

num=5
print("factorial of " , num , " is :-" , factorial(num))  # returns 120 



# 🔹 Task 2: Function to reverse a string

# We can reverse a string using slicing or loops.
# Reversing is a basic string operation useful in palindrome checking and text analysis.
# It teaches how string indexing and slicing works.
# Start from the end and go backward → reversed string.

def reverse_string(s):
     str = s
     rev_str = s[::-1]
     print("original string is :- " , str)
     print("reversed string is :- " , rev_str)

reverse_string("hello world") 



# 🔹 Task 3: Lambda function to check even/odd
# Lambda = small anonymous function that can have only one expression.
# For short, inline operations (useful in map, filter, etc.)
# Simplifies writing one-line functions.

is_even = lambda x : "Even" if x % 2 == 0 else "Odd"
print("10 is :- " , is_even(10))  # returns Even
print("7 is :- " , is_even(7))    # returns Odd




# 🔹 Task 4: Function that accepts name & age and prints formatted output
# Function with multiple parameters and string formatting.
# To take user data and display it in a readable message.
# Teaches function arguments and string formatting (f-strings).

def show_details(name, age):
    print(f"My name is {name} and I am {age} years old.")

# Example
show_details("Mohit", 22)


# Task 5: Function calc_avg(*args) to find average of given numbers
# *args allows you to pass multiple numbers into a function.

def calc_avg(*args):
     total = sum(args)
     count = len(args)
     average = total / count
     return average
print("Average:", calc_avg(10, 20, 30, 40))
