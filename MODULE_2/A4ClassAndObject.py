# 🌟 1. What is a Class?
# A class is a blueprint or template for creating objects.
# Think of it like a house plan — it defines what a house should look like (number of rooms, kitchen, etc.) but it’s not an actual house.

# Similarly, a class defines attributes (variables/data) and methods (functions/behaviors) that its objects will have.



# example 
class Car:
    # Attributes (variables)
    wheels = 4  # Class variable shared by all cars

    # Constructor (special method to initialize object)
    def __init__(self, brand, color):
        self.brand = brand      # Instance variable
        self.color = color

    # Method (behavior)
    def start_engine(self):
        print(f"The {self.color} {self.brand}'s engine started.")




# 🌟 2. What is an Object?
# An object is an instance of a class — a real-world entity created from the class blueprint.
# if class = plan,
# then object = actual house built from that plan.
# Each object has its own data (attribute values) but shares the same structure (class definition).

car1 = Car("Tesla", "Red")   # object 1
car2 = Car("BMW", "Black")   # object 2

car1.start_engine()  # The Red Tesla's engine started.
car2.start_engine()  # The Black BMW's engine started.




# Object-Oriented Programming (OOP) ka main idea yeh hai ki hum apne code ko real-world objects ki tarah likhen.
# Jaise real life mein har cheez ek object hoti hai — car, student, employee, laptop, etc.
# 👉 Example:

# Car ke features (attributes): color, brand, model
# Car ke actions (methods): start(), stop(), accelerate()
# So, in OOP:
# Class = Design / Blueprint (plan of a car)
# Object = Real instance (actual car made from plan)





# Class ek naksha (blueprint) hota hai jo batata hai ki object ke paas kaunse data (variables) aur actions (methods) honge.

# Terminology:

# Attributes / Variables → Object ka data

# Methods / Functions → Object ka behavior



# Object ek real duniya ka udaharan hai jo class se banaya gaya hai.
# Har object ke paas apne data ka set hota hai.



# ⚙️ 4. Structure of a Class (Class ka Structure)
# | Part             | Explanation (English)             | Explanation (Hindi)                             |
# | ---------------- | --------------------------------- | ----------------------------------------------- |
# | Class Definition | Using `class` keyword             | `class` likhkar define karte hain               |
# | Attributes       | Variables that store data         | Data store karne ke liye variables              |
# | Methods          | Functions that define behavior    | Kaam batane wale functions                      |
# | Constructor      | `__init__()` — initializes object | Object create hone par automatically chalta hai |
# | Object           | Instance of class                 | Class se bana hua actual entity                 |





# 💡 5. Types of Variables in Class
# | Type                  | Meaning (English)     | Meaning (Hindi)              |
# | --------------------- | --------------------- | ---------------------------- |
# | **Class Variable**    | Shared by all objects | Sabhi objects ke liye common |
# | **Instance Variable** | Unique to each object | Har object ke liye alag      |




class Student:
    school_name = "ABC School"  # class variable

    def __init__(self, name, marks):
        self.name = name        # instance variable
        self.marks = marks




# 6. Ways to Initialize an Object (Object banane ke tareeke)

# There are different ways to create and initialize objects:


print("\n constructor type \n")

# (1) Default Constructor
# Agar aap __init__ define nahi karte, to ek empty default constructor use hota hai.
# When no __init__ is defined, Python gives a default one.

class A:
    pass

obj1 = A()



# (2) Parameterized Constructor
# You pass parameters to __init__ to set values.
# Aap arguments pass karke object ke data ko set karte ho.

class A2:
    def __init__(self , name  , age):
        self.name = name
        self.age = age
    
obj2 = A2("Mohit" , 21)




# (3) Class Method as Alternative Constructor
# Use a @classmethod to create objects in another way.
# Kabhi kabhi hum data string ya alag format mein hota hai, to uske liye alternative constructor banate hain.
class A3:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    
    @classmethod
    def from_string(cls , data_str):
        name , marks = data_str.split("-")
        return cls(name , int(marks))
s3=A3.from_string("Mohit-08")
print(s3.name , "and marks is " , s3.marks)




# (4) Copying an Object
# You can copy existing objects using copy module.

import copy
s4 = copy.copy(s3)
print("this is happening by copy method \n ",s4.name)



# 🧠 7. self Keyword — (सबसे ज़रूरी)
# self ka matlab hota hai “yeh object khud”.
# Jis object ne method call kiya hai, self usko represent karta hai.
# self represents the current object (the one calling the method).


def set_marks(self, marks):
    self.marks = marks



# 💥 8. Important Terminology (OOP Vocabulary)
# | Term              | Meaning (English)               | Meaning (Hindi)                             |
# | ----------------- | ------------------------------- | ------------------------------------------- |
# | **Class**         | Blueprint or design             | Naksha ya design                            |
# | **Object**        | Instance of a class             | Class se bana hua object                    |
# | **Attributes**    | Variables inside class          | Object ke data members                      |
# | **Methods**       | Functions inside class          | Object ke kaam                              |
# | **Constructor**   | Initializes object              | Object banate waqt chalta hai               |
# | **Destructor**    | Destroys object                 | Object delete hone par chalta hai           |
# | **Encapsulation** | Hiding data                     | Data ko safe rakhna                         |
# | **Inheritance**   | Reusing code from another class | Ek class se doosri class me properties lena |
# | **Polymorphism**  | One name, many forms            | Ek hi function ka alag-alag behavior        |
# | **Abstraction**   | Hiding unnecessary details      | Sirf zaruri cheeze dikhana                  |




# 🧭 10. Class vs Object (Comparison)
# | Feature           | Class                | Object                                |
# | ----------------- | -------------------- | ------------------------------------- |
# | Definition        | Blueprint / Template | Instance of class                     |
# | Memory Allocation | No memory            | Memory allocated                      |
# | Created using     | `class` keyword      | Class name (like `obj = ClassName()`) |
# | Contains          | Attributes + Methods | Actual data of those attributes       |
# | Example           | `Car`                | `Car("Tesla", "Red")`                 |




# ✅ Summary in One Line (Final Note)

# Class → Ek design hota hai.
# Object → Us design se bana real entity.

# In short:

# Class defines how something should be,
# Object is what actually exists.