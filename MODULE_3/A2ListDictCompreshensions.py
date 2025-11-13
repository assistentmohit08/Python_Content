"""Comprehensions are compact syntactic constructs to create lists or dictionaries from iterables in a single readable line. They replace multi-line loops with a declarative expression.

यह एक छोटा और पढ़ने में आसान तरीका है किसी iterable से List या Dict बनाने का — जहाँ पहले आप loop में element जोड़ते थे।"""



# When / Where to use
"""Use when you need to transform or filter items from an iterable into a list/dict in a concise way.

Prefer them for readability when logic is simple. Avoid when the expression becomes too complex — then use a normal loop or helper function.
    
    Approach / Step-by-step

Identify source iterable (e.g., list, range).

Decide transformation expression (what each element should become).

Optionally add a condition (filter).

For dict: provide key: value expression."""




# List comprehension

num = [ 1 , 2 , 3 , 4 , 5]
square = [n*n for n in num]
evenNum = [n*n for n in num if n % 2 == 0]
print("square num is : ", square)
print("even num is : ", evenNum)





# Dictionary comprehension
num = [1 , 2 , 3 , 4 , 5]
square_dict = {n: n*n  for n in num}
print(square_dict)




# Real-life analogy
"""Like a factory machine that takes raw items on a conveyor (iterable), transforms them (expression), and only packages items that pass quality check (filter) — all in one pipeline.
जैसे एक assembly line जो कच्चा माल लेता है, उसे process करके पैक कर देता है — एक ही flow में transformation और filtering हो जाता है।"""




# 🎯 WHY WE USE IT
"""
To write cleaner and shorter code.
To transform or filter data easily.
Makes loops more expressive and readable when logic is simple.
"""




# ⏰ WHEN & WHERE TO USE

# Use when:
"""You are looping through items and want to create a new list/dict from them.

The logic is short — one line of transformation or filter."""

# Avoid when:
"""Logic becomes complex (multiple conditions or nested loops).
Then normal loops are more readable."""




# ⚙️ HOW IT WORKS (Structure)

# 🔹 List Comprehension
"""
[ expression for item in iterable if condition ]
"""

# 🔹 Dictionary Comprehension
"""{ key_expression : value_expression for item in iterable if condition }
"""




# 💡 STEP BY STEP EXAMPLE — (List Comprehension)

# Normal way (without comprehension):
"""
nums = [1, 2, 3, 4, 5]
squares = []
for n in nums:
    squares.append(n * n)
print(squares)
"""

# With comprehension:

"""squares = [n * n for n in [1, 2, 3, 4, 5]]
print(squares)
"""




# 📚 DICTIONARY COMPREHENSION
# Normal:

"""num = [1 , 2 , 3 , 4]
square_dic = {}
for n in num:
    square_dic[n] = n * n
print(square_dic)"""

# With comprehension:
"""square_dict = {n: n*n for n in [1,2,3,4]}
print(square_dict)"""





# “Write one line using list comprehension to extract only vowels from a string.”
# Example Input: "Mohit"
# Expected Output: ['o', 'i']

text = "moOhit"
vowels = [ch for ch in text if ch.lower() in 'aeiou' ]
print(vowels)