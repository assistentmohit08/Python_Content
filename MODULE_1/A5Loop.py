# 🧩 Loops & Control Flow in Python

# 🎯 Goal: Repeat tasks efficiently and control the flow of execution

# 🔹 1️⃣ What is this concept?

# Loops allow us to execute a block of code multiple times without rewriting it.
# Control flow statements (break, continue, pass, else with loops) let us manage execution logic inside loops.


# 🔹 2️⃣ Why We Use It?

# To automate repetitive tasks
# Avoid writing the same code again
# Iterate over sequences (lists, strings, ranges)


# 🔹 3️⃣ Importance

# Loops are fundamental to data processing, algorithm design, and problem-solving.
# Without loops, programs would be repetitive and inefficient.


# code implementation 
# iterate over a list 

# for loop : 
fruits = ["apple" , "bannana" , "mango"]
for fruit in fruits:
    print(fruit)



# while loop 
count = 0
while count < 5:
    print(count)
    count += 1


# break
for i in range(0 , 5):
    if i == 3:
        break
    print(i)


# continue
for i in range(0 , 5):
    if i == 3:
        continue
    print(i)


# pass : 
for i in range(0 , 5):
    pass
    print(i)



