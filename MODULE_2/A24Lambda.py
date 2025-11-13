# 🔸 Example 1:

square = lambda x : x*x
print(square(5))

"""🧠 Intuition (How It Works):

lambda x: → means function will take one argument (here x)

x**2 → means when you give input, it will return square

When you call square(5) →
→ Python puts x = 5
→ calculates 5**2 = 25
→ returns 25

So output → 25"""




# 2 : multiple parameters 
add = lambda a , b: a + b
print("addition is : ", add(2 , 3))


# 🧠 Visualization:
"""
| Step | Input    | Expression  | Output |
| ---- | -------- | ----------- | ------ |
| Pass | a=2, b=3 | a + b = 2+3 | 5      |
"""



# 3 : conditional expression inside lambda 
is_even = lambda x : "Even " if x % 2 == 0 else "Odd"
print(is_even(54))