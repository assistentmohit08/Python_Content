# ✅ Student Grade Tracker with MySQL

import mysql.connector

# -----------------------------
# 1️⃣ Connect to MySQL Database
# -----------------------------
conn = mysql.connector.connect(
    host="localhost",        # MySQL server (usually localhost)
    user="root",             # Your MySQL username
    password="root",# Your MySQL password
    database="python_project"    # Database we created
)

cursor = conn.cursor()

# -----------------------------
# 2️⃣ Add Student Function
# -----------------------------
def add_student():
    name = input("Enter student name: ")
    math = float(input("Enter Math marks: "))
    science = float(input("Enter Science marks: "))
    english = float(input("Enter English marks: "))

    total = math + science + english
    average = total / 3

    # Calculate Grade
    if average >= 90:
        grade = 'A'
    elif average >= 80:
        grade = 'B'
    elif average >= 70:
        grade = 'C'
    elif average >= 60:
        grade = 'D'
    else:
        grade = 'F'
    
    # Save student data into MySQL
    sql = "INSERT INTO students (name, math, science, english, total, average, grade) VALUES (%s, %s, %s, %s, %s, %s, %s)"
    values = (name, math, science, english, total, average, grade)
    cursor.execute(sql, values)
    conn.commit()  # Commit changes to database

    print(f"Student {name} added successfully!")

# -----------------------------
# 3️⃣ Show Students Function
# -----------------------------
def show_students():
    cursor.execute("SELECT * FROM students")  # Fetch all students
    rows = cursor.fetchall()
    
    if not rows:
        print("No students found.")
        return
    
    print("\n--- Student Grades ---")
    for row in rows:
        # row = (id, name, math, science, english, total, average, grade)
        print(f"{row[1]}: Math={row[2]}, Science={row[3]}, English={row[4]}, Total={row[5]}, Average={row[6]:.2f}, Grade={row[7]}")

# -----------------------------
# 4️⃣ Main Loop
# -----------------------------
while True:
    print("\n1️⃣ Add Student")
    print("2️⃣ Show Students")
    print("3️⃣ Exit")
    
    choice = input("Enter choice: ")
    
    if choice == '1':
        add_student()
    elif choice == '2':
        show_students()
    elif choice == '3':
        print("Exiting Student Grade Tracker.")
        conn.close()  # Close MySQL connection
        break
    else:
        print("Invalid choice. Try again.")
