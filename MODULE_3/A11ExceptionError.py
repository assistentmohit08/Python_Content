"""Learn how to detect, handle, and manage runtime errors in Python so your code never breaks unexpectedly."""


# 


"""
When you run a Python program, sometimes things go wrong —
maybe a file doesn’t exist, the user typed wrong input, or you divided by zero.

Python throws an error (exception).
If you don’t handle it → the program stops.
If you handle it → your program continues safely."""

# 🧩 REAL-LIFE ANALOGY
"""
Imagine a car with airbags 🚗💥
If an accident (error) happens, the airbag (error handler) saves the driver instead of letting him crash.
Same way, error handling saves your program from crashing."""


"""⚙️ Step 1 — The try-except Block
try:
    x = 10 / 0
except ZeroDivisionError:
    print("❌ You cannot divide by zero!")


✅ Output:

❌ You cannot divide by zero!


Explanation:

Code inside try: → may cause an error.

Code inside except: → runs only if error happens.

Hindi:
अगर try block में error आता है, तो except block उसे पकड़ लेता है।

⚙️ Step 2 — Multiple Except Blocks
try:
    num = int(input("Enter a number: "))
    print(10 / num)
except ZeroDivisionError:
    print("Cannot divide by zero!")
except ValueError:
    print("Please enter a valid number!")


✅ Output examples:

Input 0 → “Cannot divide by zero!”

Input abc → “Please enter a valid number!”

Hindi:
यह code अलग-अलग type के error को अलग तरीके से handle करता है।

⚙️ Step 3 — The else Block

else runs only if no error happens.

try:
    num = int(input("Enter a number: "))
except ValueError:
    print("Invalid input!")
else:
    print(f"Square is {num**2}")


✅ Output:

Enter a number: 4
Square is 16


Hindi:
अगर try में कोई error नहीं आया, तो else run होता है।

⚙️ Step 4 — The finally Block

finally always runs — error आए या न आए।

try:
    f = open("data.txt", "r")
except FileNotFoundError:
    print("File not found!")
finally:
    print("Closing file or cleaning resources...")


✅ Output:

File not found!
Closing file or cleaning resources...


Hindi:
finally block हमेशा चलता है — जैसे cleanup (file बंद करना, memory free करना आदि) के लिए।

⚙️ Step 5 — Catching All Errors

If you don’t know the exact error type:

try:
    x = int("abc")
except Exception as e:
    print("Error occurred:", e)


✅ Output:

Error occurred: invalid literal for int() with base 10: 'abc'


Explanation:
Exception as e captures any error and prints its reason.

Hindi:
यह generic तरीका है हर तरह का error पकड़ने का।

⚙️ Step 6 — Raising Custom Errors

You can create your own error messages using raise.

def withdraw(amount):
    if amount > 5000:
        raise ValueError("Withdrawal limit exceeded!")
    else:
        print("Withdrawal successful!")

withdraw(6000)


✅ Output:

ValueError: Withdrawal limit exceeded!


Hindi:
अगर कोई custom condition fail होती है, तो आप खुद error “raise” कर सकते हैं।

⚙️ Step 7 — Creating Custom Exception Class

If you want to define your own error type:

class InsufficientBalanceError(Exception):
    pass

def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientBalanceError("Not enough balance!")
    else:
        print("Withdrawal successful!")

try:
    withdraw(1000, 1500)
except InsufficientBalanceError as e:
    print("Error:", e)


✅ Output:

Error: Not enough balance!


Hindi:
आप अपने custom error बना सकते हैं ताकि code ज्यादा readable और meaningful हो।

⚙️ Step 8 — Real-Life Example: File Reading
try:
    with open("sales.csv") as file:
        data = file.read()
except FileNotFoundError:
    print("⚠️ File not found. Please check the file name.")
else:
    print("File read successfully.")
finally:
    print("Task complete.")


✅ Output (if file missing):

⚠️ File not found. Please check the file name.
Task complete.

💡 When and Where to Use
Situation	Use
User input might be wrong	try-except
File may not exist	FileNotFoundError
API call may fail	Exception as e
Clean up files/connections	finally
Validation logic	raise
🧠 Optimization Tip

Always:

Handle specific errors first (e.g., ZeroDivisionError)

Keep try block as small as possible

Use finally for cleanup tasks

Avoid silent except: (don’t ignore errors completely)

🧩 Mini Practice Tasks for You

1️⃣ Handle these cases:

# Case 1
a = int(input("Enter number: ")) 
b = int(input("Enter another: ")) 
print(a / b)


➡ Add error handling for:

non-numeric input

divide by zero

2️⃣ Create a custom exception called InvalidAgeError

Raise it if age < 18

Otherwise print “Eligible for voting”

💬 Hindi Recap Table
Keyword	Hindi Meaning
try	Risky code (जहाँ error हो सकता है)
except	Error पकड़ने वाला block
else	Error न हो तो चलता है
finally	हमेशा चलता है (cleanup के लिए)
raise	Custom error उठाने के लिए
Exception	सभी errors का parent class"""