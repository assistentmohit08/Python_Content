# 💡 Step 1: Why Do We Need “Intermediate Python”?

# At the beginner level, you learned how to write Python:
# loops, conditions, lists, functions — all basic building blocks.

# But now imagine you’re working in a company like Swiggy or Zerodha.
# Your manager says:

# “We have to design a backend for our app — with users, payments, orders, and reports.”

# If you just know loops and lists, that’s not enough.
# You now need to structure your code like the real world — organized, modular, and scalable.

# That’s where Object-Oriented Programming (OOP) comes in.




# Step 2: What Is Object-Oriented Programming (OOP)?

# Let’s start with a story 👇

# Imagine you’re building a Car Factory.
# You design different cars — Tesla, BMW, Ford — but they all share some basic features:

# Each car has color, model, and speed (data)

# Each car can start, accelerate, and brake (behavior)

# You don’t build every car from scratch —
# you create a blueprint once (called a class)
# and then make real cars (called objects) using that blueprint.




# OOP is a way to structure your code so that data (attributes) and behavior (methods) live together inside objects created from classes.

# Object-Oriented Programming ऐसा तरीका है जिसमें हम असली दुनिया की चीज़ों को “objects” के रूप में कोड में लाते हैं।
# हर object के अपने गुण (attributes) और क्रियाएँ (methods) होती हैं।




# 🧩 Step 3: Understanding Classes & Objects (The Heart of OOP)
# | Real World Concept | Python Equivalent      |
# | ------------------ | ---------------------- |
# | Blueprint / Design | `class`                |
# | Actual Object      | `object` or `instance` |
# | Properties         | `attributes`           |
# | Behaviors          | `methods`              |


class Car:
    def __init__(self, brand, color):
        self.brand = brand       # attribute
        self.color = color       # attribute

    def start_engine(self):
        print(f"{self.brand} engine started!")

# create object
car1 = Car("Tesla", "Red")
# car1.start_engine()


# 💡 Explanation:

# class Car: → This is the blueprint.

# __init__() → Constructor; runs automatically when you create a new car.

# self → Represents the current object (like saying “this car”).

# car1 → Real object created from the blueprint.

# Car एक design है।
# car1 उस design से बनी असली कार है।
# जब हम Car("Tesla", "Red") लिखते हैं, तो constructor अपने आप चलता है और नई कार तैयार करता है।



# ⚙️ Step 4: Instance Variables vs Class Variables

# Let’s see how variables behave differently inside a class.

class Employee:
    company = "Google" #class variable 
    def __init__(self , name , age):
        self.name = name #instance variabble(unique)
        self.age = age


    
    def comp(self , company):
        print("Company name is : ", company)



  