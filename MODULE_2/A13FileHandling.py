# 🔹 1. What is a File?

"""A file is a place on your computer where data is stored permanently — even after the program ends.
In Python, we use File Handling to work with files (open, read, write, close).

File का मतलब होता है — डेटा को स्थायी (permanent) रूप में सेव करना।
Python में हम File Handling का use करके data को पढ़ते (read), लिखते (write) और अपडेट (update) करते हैं।
"""



# 🔹 2. Why Do We Need File Handling?

"""Imagine your Banking System project — right now all the balances are stored only in memory.
Once you close the program, everything is lost.

But in a real-world application, data must be stored permanently in a file or database.

✅ That’s where File Handling is useful —
you can store transactions, logs, customer data, etc., and retrieve them later."""




# 🔹 3. How to Open a File in Python

# we used built-in open() function 


"""file = open("E:/TECHNICAL/PYTHHON/COURSE PYTHON/MODULE_2/A14example.txt" , "w")
file.write("hello !")
file.close()"""


# read the file 
"""f1 = open("E:/TECHNICAL/PYTHHON/COURSE PYTHON/MODULE_2/A14example.txt" , 'r')
content = f1.read()
print(content)
f1.close()"""



# appending data
"""
f1 = open("E:/TECHNICAL/PYTHHON/COURSE PYTHON/MODULE_2/A14example.txt" , "a")
f1.write("\nthis is again a  new line !")
f1.close()"""



# Best Practice — Using with Statement

# The with statement automatically closes the file, even if errors occur.


"""with open("E:/TECHNICAL/PYTHHON/COURSE PYTHON/MODULE_2/A14example.txt","r") as f1 :
    content = f1.read()
    print(content)"""