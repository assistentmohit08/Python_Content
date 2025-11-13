# 🧩 Conditional Statements (if, elif, else, nested, ternary operators)

# 🎯 Goal: To control the flow of program based on conditions.
# हिन्दी में लक्ष्य: शर्तों (conditions) के आधार पर अपने प्रोग्राम का flow कंट्रोल करना सीखना।


# 🔹 1️⃣ What is a Conditional Statement?
# Conditional statements allow your program to make decisions.
# They check whether a condition is True or False, and based on that, they execute specific code blocks.


# 🔹 2️⃣ Why We Use It?
# To make your program dynamic and logical. Without conditions, code always runs in one straight line.
# Conditions let your program react — like deciding login success, exam result, or weather status.


# 🔹 3️⃣ Importance
# They are the heart of decision-making in any programming language.
# Every logic — from machine learning predictions to banking systems — uses conditions.



# ✅ Basic If-Else Example:

age = int(input("Enter you age"))
if age >= 18:
    print("you are eligibile fot vote")
else:
    print("you are not eligible for vote")


# Explanation
# If the condition age >= 18 is True → “eligible” message prints.

# Otherwise → “not eligible” message prints.



# ✅ If-Elif-Else Example:

mark = int(input("Enter your marks "))

if mark >= 90:
    print("Grade A")
elif mark >= 75:
    print("Grade B")
elif mark >= 50:
    print("Grade C")
else:
    print("Grade F")
# Explanation
# The program checks each condition in order.
# The first True condition’s block executes, and the rest are skipped.
# If none are True, the else block runs.
# This structure is useful for multiple exclusive conditions.



# ✅ Nested If Example:
num = int(input("Enter a number : "))
if num > 0:
    if num % 2 == 0:
        print("positive even number")
    else:
        print("positive odd number")
elif num < 0:
    if num % 2 == 0:
        print("negative even")
    else:
        print("negative odd")
else :
    print("number is zero")




# ✅ Ternary Operator (One-line if-else):
age = 20 
res = "adult" if age>18 else "minor"
print(res)  # adult