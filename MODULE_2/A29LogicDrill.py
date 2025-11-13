# Example 1: Debugging OOP Code

# Let’s look at this code and find out what it’s doing 👇

"""class Student:
    def __init__(self , name , marks):
        self.name = name 
        self.marks = marks 

    def display(self):
        print(f"My name is {self.name} and I obtained {self.marks} marks . ")
    
s1 = Student("Mohit" , 99)
s1.display()"""


# Step-by-step Intuition

"""A class Student is created.
The __init__ method sets up name and marks.
The display() method prints info about the student.
Then one objects are created and used."""





# 🧠 Example 2: Debug the Error
"""class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def display():
        print(f"{self.name} got {self.marks} marks.")

s1 = Student("Mohit", 85)
s1.display()

"""

# 💥 Error:
"""TypeError: display() takes 0 positional arguments but 1 was given
"""

# 🧩 Explanation:
"""In class methods, the first parameter must always be self.
It refers to the current object on which the method is called."""

# So when we do:
"""s1.display()

Python automatically passes the object (s1) as the first argument —
but in the code, we didn’t define self.
That’s why it throws an error.
"""

# Fix:
"""def display(self):
    print(f"{self.name} got {self.marks} marks.")
"""





# 🧠 Example 3: Instance vs Class Variables Debug
"""class Employee:
    company = "Google"   # class variable

    def __init__(self, name):
        self.name = name

e1 = Employee("Mohit")
e2 = Employee("Riya")

e1.company = "Microsoft"
print(e1.company)
print(e2.company)
"""

# Intuition:
"""company is a class variable → shared by all objects.

But when you assign e1.company = "Microsoft",
Python creates a new instance variable for that object only.

So now:

e1 has its own company = "Microsoft"

e2 still refers to the class-level variable company = "Google" """





# 🧠 Example 4: Inheritance Debugging
"""class Animal:
    def speak(self):
        print("Animal speaking")

class Dog(Animal):
    def bark(self):
        print("Dog barking")

d = Dog()
d.speak()
d.bark()
"""

# No error — inheritance works fine.
# Now let’s intentionally make a small mistake.

# ⚠️ Bug Example:

"""class Animal:
    def __init__(self):
        print("Animal created")

class Dog(Animal):
    def __init__(self):
        print("Dog created")

d = Dog()"""

# Output:
# Dog created
"""Problem → Animal.__init__() didn’t run!
Why? Because when we override __init__() in the child class,
the parent constructor doesn’t run automatically."""

# ✅ Fix:

# Call parent constructor manually:

"""class Animal:
    def __init__(self):
        print("Animal created")

class Dog(Animal):
    def __init__(self):
        super().__init__()
        print("Dog created")
d = Dog()"""





# 🧩 Example 5: Polymorphism Debugging
"""class Bird:
    def intro(self):
        print("There are many types of birds.")
    def flight(self):
        print("Most of them can fly.")

class Penguin(Bird):
    def flight(self):
        print("Penguins can’t fly but can swim.")

obj = Bird()
obj2 = Penguin()

obj.intro()
obj.flight()

obj2.intro()
obj2.flight()
"""

# Polymorphism allows the same function name (flight) to behave differently for different classes.