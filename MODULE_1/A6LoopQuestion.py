# questions : print all even number  from 1 to 20 
print("all even number from 1 to 20 is \n")
for i in range(1 , 20):
    if i % 2 == 0:
        print(i)
    


# 🔹 Task 2: Print Fibonacci sequence using a while loop
# 1️⃣ What is the concept?
# Fibonacci sequence — a series where each number is the sum of the previous two.

# 2️⃣ Why we use it?

# It teaches how to manage loop-based logic and variable updates.

# 3️⃣ Importance

# Fibonacci is used in algorithms, dynamic programming, and pattern generation.

# 4️⃣ Intuition

# Start with 0 and 1, then keep adding:

print("\nFibonacci sequence up to 10 terms:\n")
n = 20
a , b = 0 , 1
while 0 < n:
    print(a)
    a , b = b , a + b
    n -= 1



# 🔹 Task 3: Use break to stop printing numbers when 7 is reached
# 1️⃣ What is the concept?

# We’ll use break inside a loop to stop execution when a condition is met.

# 2️⃣ Why we use it?

# To exit from a loop immediately when a certain condition occurs.

# 3️⃣ Importance

# break helps in controlling loop flow — essential for optimization.

# 4️⃣ Intuition

# When number reaches 7 → stop printing.

for num in range(1 , 10):
    if num == 7:
        break
    print(num)



# 🔹 Task 4: Use continue to skip multiples of 3 in range 1–10
print("\nSkipping multiples of 3 from 1 to 10:\n")
for num in range(1 , 10):
    if num % 3 == 0:
        continue
    print(num)



# 🔹 Task 5: Sum all numbers in a list using a loop
num = [1 ,2 ,3 ,4 , 5]
total = 0
for number in num :
    total += number
print("\nSum of all numbers in the list is :" , total)