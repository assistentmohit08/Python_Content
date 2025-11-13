# 8️⃣ Nested Dictionary

students = {
    "101":{"name":"John", "age":21, "courses":["Math", "Physics"]},
    "102":{"name":"Emma", "age":22, "courses":["Biology", "Chemistry"]},
    "103":{"name":"Mike", "age":20, "courses":["History", " Geography"]}
}
print(students)

for key , value in students.items():
    print("Student ID:", key)
    for k , v in value.items():
        print(k , ":", v)
    print()