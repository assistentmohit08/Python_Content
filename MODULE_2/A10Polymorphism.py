# What Does “Polymorphism” Mean?
# “Poly” = many
# “Morph” = forms

# So, Polymorphism means ‘many forms’ —

# the same function or method name behaving differently depending on the object that calls it.

# Same name — different behavior.

# Polymorphism का मतलब है —
# एक ही नाम के function का अलग-अलग object के लिए अलग behavior होना।



# Why Polymorphism is Important

# Imagine you have multiple classes:

# Dog
# Cat
# Cow

# Each animal can “speak”, but in their own way 🐶🐱🐮.
# So, instead of writing separate function names like dog_bark(), cat_meow(), etc.,
# we just define one method name — speak() —
# and let each class decide what to do.

# That’s Polymorphism.




# Example: Same Method, Different Behavior
"""
class Dog:
    def speak(self):
        return "woof !"

class Cat:
    def speak(self):
        return "Meow!"

class Cow:
    def speak(self):
        return "MOO!"

# using the same method name 
animal = [Dog() , Cat() , Cow()]
for a in animal:
    print(a.speak())
    
"""


# Two Main Types of Polymorphism in Python
# | Type                                  | Description                                | Example           |
# | ------------------------------------- | ------------------------------------------ | ----------------- |
# | **Compile-time (Method Overloading)** | Same method name with different parameters | Limited in Python |
# | **Runtime (Method Overriding)**       | Redefine parent’s method in child class    | Fully supported ✅ |





# Method Overriding (Main Type in Python)

# If a child class defines a method with the same name as the parent,
# the child’s version overrides the parent’s.

"""class Bird:
    def fly(self):
        print("bird can fly")
    
class penguin(Bird):
    def fly(self):
        print("penguins can't fly !")

b = Bird()
p = penguin()

b.fly()
p.fly()"""




# Polymorphism ka matlab hota hai — “ek hi cheez ke kai roop”.
# Yaani, ek function ya object alag-alag tarike se behave karta hai, situation ke hisaab se.

# Example:

# Tumhare paas ek function hai add().

# Agar number do to wo addition karega.

# Agar string do to wo combine karega (concatenate).
# Matlab same function name, but different behaviour — that’s polymorphism.




# | Type                                        | Description                                                                                                | Example              |
# | ------------------------------------------- | ---------------------------------------------------------------------------------------------------------- | -------------------- |
# | 1️⃣ Compile-time Polymorphism (Overloading) | Same function name, different parameters (Python doesn’t support true overloading, but we can simulate it) | Function Overloading |
# | 2️⃣ Run-time Polymorphism (Overriding)      | Child class changes the behaviour of parent class method                                                   | Method Overriding    |





"""class speak:
    def say(self):
        return 

class India(speak):
    def say(self):
        print("Namaste")

class American(speak):
    def say(self):
        print("Hello")
         
class French(speak) :
    def say(self):
        print("Bonjour")

for speak in [India() , American() , French()]:
    speak.say()"""




# Function Overloading (Compile-Time Polymorphism)
# Same function name, but can take different number or types of arguments.

# Python Note:
# Python doesn’t support true overloading like C++ or Java, but we can mimic it using default arguments or *args.

"""
class MathOperation:
    def add(self, a=0, b=0, c=0):
        return a + b + c

obj = MathOperation()
print(obj.add(2, 3))        # 5
print(obj.add(2, 3, 4))     # 9
print(obj.add())            # 0
"""



# Method Overriding (Run-Time Polymorphism)
# This is very important and commonly asked in interviews.

# 🧠 Concept:

# When the child class defines a method with the same name as the parent class,
# the child’s method overrides the parent’s version.

"""class Animal:
    def sound(self):
        print("Animals make sounds")

class Dog(Animal):
    def sound(self):
        print("Dog barks")

class Cat(Animal):
    def sound(self):
        print("Cat meows")

# Run-time polymorphism
for animal in [Dog(), Cat(), Animal()]:
    animal.sound()
"""



# Real-World Use Case (Interview Style)

# Scenario:
# Suppose you’re working on a payment system.
# There are different payment types → CreditCard, PayPal, UPI, etc.

# Each has a method make_payment() but works differently.


"""class Payment:
    def make_payment(self):
        pass

class CreditCard(Payment):
    def make_payment(self):
        print("Paid using Credit Card")

class PayPal(Payment):
    def make_payment(self):
        print("Paid using PayPal")

class UPI(Payment):
    def make_payment(self):
        print("Paid using UPI")

# Run-time polymorphism
for method in [CreditCard(), PayPal(), UPI()]:
    method.make_payment()
"""

# 


"""
| ❓ Question                                    | 💬 Model Answer                                                                                                                         |
| --------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| What is polymorphism?                         | Polymorphism means one name having many forms — where the same method or function behaves differently depending on the object or input. |
| What are the types of polymorphism in Python? | Function Overloading and Method Overriding.                                                                                             |
| Does Python support method overloading?       | Not directly, but we can achieve it using default arguments or `*args`.                                                                 |
| How is polymorphism implemented at runtime?   | Through method overriding — when a child class changes a parent’s method behavior.                                                      |
| Give a real-world example.                    | Different payment methods having the same `make_payment()` method but different actions.                                                |
| What’s the benefit of polymorphism?           | It increases flexibility, scalability, and code reusability in OOP programs.                                                            |
"""