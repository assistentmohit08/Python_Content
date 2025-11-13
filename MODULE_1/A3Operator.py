# 1) What is this concept?

# English:
# Operators are symbols or keywords that perform operations on values and variables. Operator precedence defines the order in which operators are evaluated in an expression.

# हिन्दी:
# Operators वे symbols या keywords हैं जो values और variables पर operations करते हैं। Operator precedence यह तय करता है कि एक expression में कौन-सा operator पहले evaluate होगा।



# 2) Why we use it?

# English:
# To perform arithmetic, compare values, combine boolean conditions, manipulate bits, test membership/identity, and assign/update values. Precedence ensures expressions are evaluated predictably.

# हिन्दी:
# Numbers जोड़ने, values compare करने, boolean conditions जोड़ने, bits संभालने, membership/identity टेस्ट करने और variables assign/update करने के लिए usamos करते हैं। Precedence expression को predictable तरीके से evaluate करने में मदद करता है।



# 3) Importance

# English:
# Knowing all operator types prevents bugs and logical errors. Knowing precedence prevents unexpected results in complex expressions.

# हिन्दी:
# सभी operator types जानना bugs और logic गलतियों से बचाता है। Precedence पता होने पर जटिल expressions में अचम्भित परिणाम नहीं मिलेंगे।


# 4) Proper Intuition (brief)

# English:

# Think of arithmetic like math rules (multiply before add).

# Comparisons compare values and return True/False.

# Logical operators combine conditions.

# Assignment operators change variables.

# Bitwise operate on binary bits.

# Membership/Identity test relationships, not compute values.



# 1. Arithmetic Operators
a = 10
b = 3
print("Add:", a + b)          # 13
print("Sub:", a - b)          # 7
print("Mul:", a * b)          # 30
print("Div:", a / b)          # 3.3333333333333335
print("Floor Div:", a // b)   # 3
print("Modulus:", a % b)      # 1
print("Power:", a ** b)       # 1000

# 2. Assignment Operators
x = 5
x += 2   # x = x + 2  -> 7
x *= 3   # x = x * 3  -> 21

# 3. Comparison Operators (return True/False)
print(a == b)   # False
print(a != b)   # True
print(a > b)    # True
print(a <= 10)  # True

# 4. Logical Operators (on booleans / truthy values)
p = True
q = False
print(p and q)   # False
print(p or q)    # True
print(not p)     # False

# 5. Bitwise Operators (operate on integer bits)
n = 6   # binary 110
m = 3   # binary 011
print("AND:", n & m)   # 2  (010)
print("OR:", n | m)    # 7  (111)
print("XOR:", n ^ m)   # 5  (101)
print("Left shift:", n << 1)  # 12 (1100)
print("Right shift:", n >> 1) # 3  (011)

# 6. Membership Operators (for sequences/collections)
name = "Mohit"
lst = [1,2,3]
print('M' in name)      # True
print(2 in lst)         # True
print(5 not in lst)     # True

# 7. Identity Operators (object identity)
a = [1,2,3]
b = a
c = [1,2,3]
print(a is b)   # True   (same object)
print(a is c)   # False  (different objects with same content)
print(a == c)   # True   (content equal)

# 8. Ternary (conditional) operator
num = 4
res = "Even" if num % 2 == 0 else "Odd"
print(res)  # Even


num2 = 3
res2 = "even" if num2 % 2 == 0 else "odd"
print(res2)



# Operator Precedence (Highest → Lowest) — with examples
# We list most common operators in Python from highest precedence to lowest. Use parentheses () to force order.

# () — Parentheses (explicit grouping)

# Example: (2 + 3) * 4 → parentheses first → 5 * 4 = 20.

# ** — Exponentiation (right associative)

# Example: 2 ** 3 ** 2 → 2 ** (3 ** 2) → 2 ** 9 = 512.

# +x, -x, ~x — Unary plus, minus, bitwise NOT

# Example: -3 ** 2 is -(3 ** 2) = -9 (because ** before unary -).

# *, /, //, % — Multiplication, Division, Floor div, Modulus

# Example: 10 / 3 * 2 → left to right: (10/3)=3.333... *2 = 6.666...

# +, - — Addition and subtraction

# Example: 2 + 3 * 4 → 3*4 first → then +2 → 14.

# << , >> — Bitwise shifts

# & — Bitwise AND

# ^ — Bitwise XOR

# | — Bitwise OR

# Comparison operators: ==, !=, >, >=, <, <=, is, is not, in, not in

# Example: 3 < 4 == True Python chains comparisons: 3 < 4 and 4 == True (be careful).

# not — Logical NOT

# and — Logical AND

# or — Logical OR

# if-else — Ternary conditional x if cond else y

# lambda — Lambda expressions (lowest)