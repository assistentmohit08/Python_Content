# 1️⃣ What is String Formatting / f-Strings?
# String formatting का use तब किया जाता है जब हमें string में variable values या expressions डालने हों।
# f-Strings Python 3.6 में आए — ये fast, readable और आसान तरीके हैं string बनाने के लिए।


# 💭 2️⃣ Why We Use String Formatting / f-Strings

# Makes code cleaner and readable

# Avoids messy concatenations with +

# Allows dynamic content generation (user input, variables, calculations)

# Variables
name = "Mohit"
age = 22
salary = 45000.75

# Using f-String
print(f"Hello {name}, you are {age} years old.")
print(f"Next year, you will be {age + 1} years old.")
print(f"Your salary is ${salary:.2f}")  # Format float to 2 decimal places

# Using format() method (older style)
print("Hello {}, you are {} years old.".format(name, age))
print("Your salary is ${:.2f}".format(salary))


# ⚙️ 7️⃣ Key Notes / Cheatsheet
# | Method           | Purpose                        | Example                     |
# | ---------------- | ------------------------------ | --------------------------- |
# | `f""`            | Embed variables or expressions | `f"Hi {name}"`              |
# | `{variable:.2f}` | Format float                   | `{salary:.2f}` → 2 decimals |
# | `format()`       | Older style formatting         | `"Hello {}".format(name)`   |
# | `%`              | C-style formatting             | `"Hi %s" % name`            |


price = 49.9901211
print(f"the price is ${price:.2f}")
print("the price is ${:.2f}".format(price))