# 🔹 1. What is a CSV File?

"""A CSV (Comma-Separated Values) file is a simple text file that stores data in rows and columns, separated by commas.
Each line represents a record, and each column represents a field."""


# 📄 Example — students.csv:
"""Name,Age,Course
Mohit,22,Data Science
Riya,21,AI & ML
Arjun,23,Web Development
"""



# 🔹 2. Why Do We Use CSV Files?
"""✅ They are lightweight and easy to share
✅ Almost every data tool (Excel, Power BI, SQL, Pandas) supports them
✅ Used in real projects for reports, datasets, and data exchange between systems"""



# 🔹 3. Reading a CSV File in Python

"""import csv
with open("E:/TECHNICAL/PYTHHON/COURSE PYTHON/MODULE_2/A17Student.csv" , "r") as f:
    csv_reader = csv.reader(f)
    for row in csv_reader:
        print(row)"""



# Skipping the Header Row

"""import csv

with open("E:/TECHNICAL/PYTHHON/COURSE PYTHON/MODULE_2/A17Student.csv" , "r") as file:
    reader = csv.reader(file)
    next(reader)  # skip header
    for row in reader:
        print(f"Name: {row[0]}, Age: {row[1]}, Course: {row[2]}")
"""



# Writing Data to a CSV File
# Let’s create a new CSV file from scratch.

"""import csv

with open("employees.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Name", "Department", "Salary"])
    writer.writerow(["Mohit", "Data Analytics", 50000])
    writer.writerow(["Riya", "AI Research", 60000])
    writer.writerow(["Arjun", "Web Dev", 55000])

print("✅ CSV file created successfully!")

"""


# Writing Using DictWriter

# You can also write a CSV directly from dictionaries (like saving structured data).

"""import csv

employees = [
    {"Name": "Suresh", "Department": "Finance", "Salary": 70000},
    {"Name": "Priya", "Department": "HR", "Salary": 45000},
]

with open("employees_new.csv", "w", newline="") as file:
    fieldnames = ["Name", "Department", "Salary"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(employees)
"""