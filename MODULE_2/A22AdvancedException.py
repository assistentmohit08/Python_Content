"""When your program runs, sometimes unexpected errors occur — for example, dividing by zero, opening a missing file, or wrong data input.
These are called exceptions.

If we don’t handle them, the program crashes.
If we handle them properly, the program runs smoothly and safely."""

"""
हर असली प्रोजेक्ट में errors तो होंगे ही।
अगर हम उन्हें संभालेंगे नहीं तो प्रोग्राम बीच में रुक जाएगा।
इसलिए हम exception handling का इस्तेमाल करते हैं ताकि प्रोग्राम किसी भी error को gracefully handle करे।"""

# 🕹️ When to Use Exception Handling?

"""Use it when your program interacts with:
Files (file may not exist)
Databases
User input (user may enter wrong type)
Network or APIs (server may fail)
Data conversions (like int("abc"))"""




# 
try:
    num = int(input("Enter a number : "))
    res = 10 / num
    print(res)

except ZeroDivisionError:
    print("You cannot divide by zero")

except ValueError:
    print("Please enter a valid Integer")

else:
    print("everything ran perfectly")

finally:
    print("finally")

"""
| Block     | Meaning                     | When it Runs         | Example Use            |
| --------- | --------------------------- | -------------------- | ---------------------- |
| `try`     | Code that might cause error | Always               | risky code             |
| `except`  | Handles the error           | Only if error occurs | error handling         |
| `else`    | Runs if no error happens    | No exception         | confirmation           |
| `finally` | Always runs                 | Always               | cleanup, close file/db |
"""