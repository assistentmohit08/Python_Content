# ⚙️ Example 1: Single Inheritance

"""class A:
    def func1(self):
        print("this is parent class")
    
class A1(A):
    def func2(self):
        print("this is child class")
    
obj1 = A1()
obj1.func1()"""

# ✅ A1 can use both func1() and func2().



# ⚙️ Example 2: Multilevel Inheritance

"""class A:
    def func1(self):
        print("this is grand parent")

class A1(A):
    def func2(self):
        print("this is parent")

class A2(A1):
    def func3(self):
        print("this is child ")

obj = A2()
obj.func1()
obj.func2()
obj.func3()"""

# ✅ A2 inherited everything — a “chain” of inheritance.




# ⚙️ Example 3: Multiple Inheritance

"""class A:
    def func1(self):
        print("father property")

class B:
    def func2(self):
        print("Mother property")

class C(A , B):
    def func3(self):
        print("child property")

obj = C()
obj.func1()
obj.func2()
obj.func3()"""

# ✅ Child inherits from both parents.

# 🧠 But: if both parent classes have the same method name —
# Python follows MRO (Method Resolution Order) —
# it checks from left to right.





# ⚙️ Example 4: Hierarchical Inheritance
"""class Person:
    def info(self):
        print("This is Person")

class Student(Person):
    def study(self):
        print("I am studying")

class Teacher(Person):
    def teach(self):
        print("I am teaching")

s = Student()
t = Teacher()
s.info()
t.info()
"""


# 🧩 Example 5: Hybrid Inheritance
# Combination of multiple inheritance types.
"""class A:
    def featureA(self):
        print("Feature A")

class B(A):
    def featureB(self):
        print("Feature B")

class C(A):
    def featureC(self):
        print("Feature C")

class D(B, C):   # Hybrid (Multiple + Multilevel)
    def featureD(self):
        print("Feature D")

obj = D()
obj.featureA()
obj.featureB()
obj.featureC()
obj.featureD()"""


# ✅ Both Student and Teacher inherit from the same parent.


# Why Inheritance is Useful
# | Benefit           | Description                              |
# | ----------------- | ---------------------------------------- |
# | ✅ Reusability     | No need to repeat code                   |
# | ✅ Maintainability | Easy to modify base class and update all |
# | ✅ Extensibility   | Can add new features easily              |
# | ✅ Readability     | Logical structure, real-world modeling   |



# one questions 
"""
class Vehicle :
    def __init__(self  , brand , model):
        self.brand = brand 
        self.model = model
    
    def show_info(self):
        print(f"Brand : {self.brand}")
        print(f"Model : {self.model}")
    
class Car(Vehicle) : 
    def __init__(self , brand , model , fuel ):
        super().__init__(brand ,model)
        self.fuel = fuel
    
    def show_car_info(self):
        self.show_info()
        print(f"fuel type is : {self.fuel}")

car1 = Car("Tata" , "Nexon" , "Electric")
car1.show_car_info()
"""



# | ❓Question                                | 💬 Example Answer                                                                                             |
# | ---------------------------------------- | ------------------------------------------------------------------------------------------------------------- |
# | What is inheritance in OOPs?             | Inheritance allows a child class to use properties and methods of a parent class, promoting code reusability. |
# | What are types of inheritance in Python? | Single, Multiple, Multilevel, Hierarchical, and Hybrid.                                                       |
# | What is `super()` used for?              | It is used to call the parent class constructor or methods from the child class.                              |
# | Give a real-life example.                | Vehicle → Car → ElectricCar. Each child inherits attributes from its parent.                                  |
# | What happens if we don’t use `super()`?  | The parent’s `__init__`() won’t execute automatically, so attributes may not get initialized.                 |
