# 1️⃣ Write a program to read a file and count the number of words.



# with open("E:/TECHNICAL/PYTHHON/COURSE PYTHON/MODULE_1/A30A.txt","r") as f1:
#     content = f1.read()
#     words = content.split()
#     print("total words in file are : " , len(words))



# 2️⃣ Create a file and store even numbers from 1 to 20.



# with open("E:/TECHNICAL/PYTHHON/COURSE PYTHON/MODULE_1/A30A.txt" , "w") as f2:
#     f2.write("Even numbers from 1 to 20 are : \n")
#     for i in range(1 , 21):
#         if i % 2 == 0:
#             f2.write(str(i) + "\n")




# 3️⃣ Append user input to a file without overwriting it.



# user_data = input("Enter text to add: ")
# with open("E:/TECHNICAL/PYTHHON/COURSE PYTHON/MODULE_1/A30A.txt", "a") as f:
#     f.write(user_data + "\n")





# 4️⃣ Write a Python script to copy content from one file to another.



# with open ("E:/TECHNICAL/PYTHHON/COURSE PYTHON/MODULE_1/A30A.txt" , "r") as source:
#     content = source.read()

# with open("E:/TECHNICAL/PYTHHON/example.txt" , "w") as dest:
#     dest.write(content)





# 5️⃣ Write and read data from a .json file.




# import json

# employee = {"name": "Ravi", "age": 25, "dept": "Data Science"}

# # Write JSON
# with open("employee.json", "w") as f:
#     json.dump(employee, f)

# # Read JSON
# with open("employee.json", "r") as f:
#     data = json.load(f)
#     print(data)




# 6️⃣ Read a CSV file and print all student names whose marks > 80





# import csv
# with open("students.csv", "r") as f:
#     reader = csv.DictReader(f)
#     for row in reader:
#         if int(row["marks"]) > 80:
#             print(row["name"])





