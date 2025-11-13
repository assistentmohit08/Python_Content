# What is Abstraction?

# Abstraction means hiding unnecessary details and showing only essential features to the user.

# “Show what is necessary — hide how it’s done.”

# Abstraction का मतलब है —
# उपयोगकर्ता (user) को केवल ज़रूरी चीज़ दिखाना और अंदर की जटिल (complex) details छुपाना।

# जैसे —

# जब आप car चलाते हो, आपको बस steering, brake, accelerator दिखता है।
# लेकिन engine के अंदर क्या चल रहा है — वो hidden होता है।
# 👉 यही Abstraction है।



# Why We Need Abstraction
"""Think of real-world systems like:

Car (we don’t need to know engine design)

ATM (we don’t need to know bank database structure)

Mobile (we don’t see internal circuits)

All of them hide internal complexity
and show a simple interface to interact with —
That’s what we also do in software using Abstraction."""



# Technical Definition
"""Abstraction allows us to define a template or interface that tells what needs to be done, but not how it’s done.

We achieve it in Python using Abstract Classes and Abstract Methods."""



# Intuition / Real-Life Example

"""🚗 Example: Car Driving

When you drive a car:

You only use the steering, brakes, accelerator, gear

You don’t know how the engine, fuel system, or transmission works inside.

So — you’re using the car, without knowing the internal complexity.
That’s Abstraction!"""



# Why We Use Abstraction

"""
Abstraction ka use isliye hota hai taki user ko system simple aur easy lage.
Usse andar ke implementation ke baare me tension na ho.
Aur ye code ko secure aur organized banata hai."""




# How Abstraction Works in Python

"""Python supports abstraction using the abc module (Abstract Base Classes).

👉 ABC = Abstract Base Class
👉 It means: A class that cannot be directly used to create objects.
It only provides a blueprint for child classes."""



# 📜 Step-by-step Explanation
# Step 1️⃣ – Import abc module

from abc import ABC , abstractmethod

# Step 2️⃣ – Create abstract base class
class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass

"""Here:
Vehicle is an abstract class
start() is an abstract method (no body)
You can’t create an object of this class directly"""


# Step 3️⃣ – Create subclass that implements it
class Car(Vehicle):
    def start(self):
        print("Car engine start with a key !")
    
class Bike(Vehicle):
    def start(self):
        print("Bike start with a kick")

# Step 4️⃣ – Use it
car = Car()
bike = Bike()

car.start()
bike.start()


# Understanding Intuition Behind Abstract Class
"""
An abstract class acts like a blueprint —
it tells “what should be done,” but not “how.”
The child classes decide how to do it.

Abstract class ek blueprint ki tarah hota hai —
ye batata hai “kya karna hai,” lekin “kaise karna hai” ye child class batata hai.
"""




# Real-Life Example
print("\n\n New example \n")
"""
💳 Example: Payment System

Every payment method has the same process:
Start Payment
Make Transaction
Show Success Message
But, how it does it depends on the payment type."""


from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def make_payment(self, amount):
        pass

class CreditCardPayment(Payment):
    def make_payment(self, amount):
        print(f"Processing Credit Card payment of ₹{amount}")

class PayPalPayment(Payment):
    def make_payment(self, amount):
        print(f"Processing PayPal payment of ₹{amount}")

# Use
p1 = CreditCardPayment()
p2 = PayPalPayment()

p1.make_payment(5000)
p2.make_payment(3000)



"""
| ❓Question                                                     | 💬 Smart Answer                                                                                               |
| ------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- |
| What is abstraction?                                          | Abstraction means hiding implementation details and showing only essential information to the user.           |
| How is abstraction implemented in Python?                     | Using the `abc` module and `@abstractmethod` decorator.                                                       |
| What is an abstract class?                                    | A class that contains one or more abstract methods and cannot be instantiated directly.                       |
| Why do we need abstraction?                                   | To make code simple, clean, secure, and to ensure every subclass implements specific functionality.           |
| What is the difference between abstraction and encapsulation? | Encapsulation hides data inside a class, while abstraction hides internal logic and complexity from the user. |
"""



