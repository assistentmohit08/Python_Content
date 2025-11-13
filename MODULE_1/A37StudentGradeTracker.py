# This is more advanced than mini projects and will combine everything you’ve learned in Module 1:
# Functions
# Loops
# Conditional Statements
# Dictionaries & Lists
# File handling (optional)
# Input/Output


# 1️⃣ What is this project?

# 👉 A program to store, calculate, and display student grades.
# Add new students
# Record marks in multiple subjects
# Calculate total, average, and grade (A, B, C…)
# Display all students with results



# 2️⃣ Why we use it?

# Helps practice data storage & retrieval
# Strengthens loops and conditional logic
# Real-world use: any grading/reporting system



# start  program 


students = []

def add_student():
    name = input("Enter student name: ")
    math = float(input("Enter Math marks: "))
    science = float(input("Enter Science marks: "))
    english = float(input("Enter English marks: "))

    total = math + science + english
    average = total / 3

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
    
    students.append({
        'name':name , 
        'marks':{'Math':math , 'Science':science , 'English':english},
        'total':total ,
        'average':average ,
        'grade':grade
    })
    print(f"Student {name} addede succesfully")


# ...existing code...
def show_students():
    if not students:
        print("No students found.")
        return
    print("\n--- Student Grades ---")
    for s in students:
        marks = s.get('marks', {})
        math = marks.get('Math', marks.get('math', 0))
        science = marks.get('Science', marks.get('science', 0))
        english = marks.get('English', marks.get('english', 0))
        print(f"{s['name']}: Math={math}, Science={science}, English={english}, Total={s['total']}, Average={s['average']:.2f}, Grade={s['grade']}")
# ...existing code...


# Main Loop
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
        break
    else:
        print("Invalid choice. Try again.")