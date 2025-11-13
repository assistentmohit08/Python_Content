# Inheritance means “taking something from someone else.”
# In OOP, it means —

# A child class can inherit (use) properties and methods from a parent class.

# So, instead of rewriting the same code again and again,
# we can reuse existing logic and extend it.



# Inheritance का मतलब होता है —
# एक class (child) दूसरे class (parent) की properties और methods को अपनी class में इस्तेमाल करना।
# इससे code बार-बार लिखने की ज़रूरत नहीं पड़ती।




# Why Do We Need Inheritance?
# Let’s say we have a class Person that defines name and age.

# Now we want two new classes:

# Student (has roll number, marks)

# Teacher (has subject, salary)

# Both are people, right?
# So instead of writing name and age again for both,
# we’ll inherit those features from the Person class.





# Basic Syntax of Inheritance
"""class Parent:
    # parent class
    pass

class Child(Parent):
    # child class inherits Parent
    pass
"""


class Person:
    def __init__(self , name , age):
        self.name = name 
        self.age = age
    
    def show(self):
        print(f"My name is {self.name} and my age is {self.age}")

class Student(Person):
    def __init__(self ,name , age , roll):
        # inherit name and age frim parent class 
        super().__init__(name , age)
        self.roll = roll
    
    def show_student(self):
         self.show() #calling parent class method
         print(f"this is child class  method calling {self.roll}")


s = Student("Mohit" , 21 , 101)
# s.show_student()
s.show()




# 🧱 6️⃣ Types of Inheritance in Python
# Python supports 5 types of inheritance 👇
# | Type                            | Description                                | Example                                    |
# | ------------------------------- | ------------------------------------------ | ------------------------------------------ |
# | **1. Single Inheritance**       | One child inherits from one parent         | `Student(Person)`                          |
# | **2. Multilevel Inheritance**   | Child → Parent → Grandparent               | `Baby -> Father -> GrandFather`            |
# | **3. Multiple Inheritance**     | One child inherits from multiple parents   | `SmartPhone(Phone, Camera)`                |
# | **4. Hierarchical Inheritance** | Multiple children inherit from same parent | `Student` and `Teacher` both from `Person` |
# | **5. Hybrid Inheritance**       | Combination of above                       | A mix (e.g., Multiple + Multilevel)        |
