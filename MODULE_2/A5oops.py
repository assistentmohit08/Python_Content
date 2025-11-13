# ⚙️ 1️⃣ CONSTRUCTOR (__init__)
# When you create an object, Python needs to “set it up.”
# The constructor is a special method that runs automatically when you create an object.
# It usually initializes (sets up) the data or attributes of that object.



# 🧩 Example 1 — Without Constructor

"""class Car:
    def start_engine(self):
        print("Engine started!")

my_car = Car()
my_car.start_engine()
"""


# 🧩 Example 2 — With Constructor
"""class Car:
    def __init__(self, brand, color):  # constructor
        self.brand = brand
        self.color = color
        print(f"{self.brand} car in {self.color} color created!")

my_car = Car("Tesla", "Red")"""




# What happened?

# __init__() runs automatically.
# It receives parameters (brand, color).
# It assigns them to the object (using self.brand, self.color).




# 🧩 2️⃣ INSTANCE VARIABLES
# Instance variables are data unique to each object.
# They are stored separately for every object you create..
# Instance variables हर object के लिए अलग-अलग value रखती हैं।
# जैसे हर student का नाम और marks अलग होते हैं।


"""
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

s1 = Student("Mohit", 90)
s2 = Student("Ananya", 85)

print(s1.name, s1.marks)  # Mohit 90
print(s2.name, s2.marks)  # Ananya 85


"""


# 🧩 3️⃣ CLASS VARIABLES
# A class variable is shared among all objects of that class.
# It belongs to the class, not to any one object.

# Class variable सब objects में common होती है।
# अगर आप class variable बदलते हैं, तो वो सब objects पर लागू होती है।



"""class Student:
    school = "ABC Public School"   # class variable

    def __init__(self, name):
        self.name = name           # instance variable

s1 = Student("Ravi")
s2 = Student("Sneha")

print(s1.school)  # ABC Public School
print(s2.school)  # ABC Public School
Student.school = "XYZ International"
print(s1.school)  # XYZ International
print(s2.school)  # XYZ International
"""




# 🧩 4️⃣ TYPES OF METHODS
# Every method (function inside a class) is used for a purpose.
# There are 3 types of methods in OOP.



# 🔹 (A) Instance Method

# Works with object data (instance variables).
"""
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def get_details(self):     # instance method
        print(f"Name: {self.name}, Marks: {self.marks}")

s1 = Student("Riya", 95)
s1.get_details()
"""



# 🔹 (B) Class Method

# Works with class data (class variables), not with object data.
# It’s defined using the decorator @classmethod.


"""class Student:
    school = "ABC School"

    @classmethod
    def get_school(cls):   # 'cls' refers to the class itself
        print(f"School Name: {cls.school}")

Student.get_school()"""




# 🔹 (C) Static Method

# Doesn’t work with self or cls.
# It’s used for general utility work — logical operations that don’t depend on object or class data.

"""
class MathOps:
    @staticmethod
    def add(a , b):
        return a+b

print(MathOps.add(2,2))"""




# 🧩 5️⃣ The self Keyword — The Core Link/
# self is a reference to the current object —
# it lets you access the object’s data and methods inside the class.


"""class Dog:
    def __init__(self , name):
        self.name = name
    
    def speak(self):
        print(f"{self.name} says woof!!!!")
    
dog1 = Dog("Rebla")
dog1.speak()
"""

# self उस object को represent करता है जिस पर method call हुआ है।