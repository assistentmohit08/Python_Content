# 🧠 What is OOP?
# OOP is a way of structuring your code where we think in terms of objects — like real-world entities — and how they interact with each other.

# OOP कोड लिखने का ऐसा तरीका है जिसमें हम objects (वस्तुओं) के रूप में सोचते हैं — जैसे असली दुनिया में चीजें होती हैं। हर object के attributes (गुण) और methods (क्रियाएँ) होते हैं।




# 🧩 Example Analogy: Real World vs Code

# Real Life:
# Think of a Car.
# A car has:

# Attributes → color, model, speed

# Behaviors → start(), accelerate(), brake()




# In Python (Code):
# We can represent it as a Class and Object.
class Car :
    def __init__ (self , brand , color):
        self.brand = brand
        self.color = color
    
    def start(self):
        print(f"{self.brand} Car is starting  ! ")
    
my_car = Car("Tesla" , "red")
my_car.start()

# यहाँ Car एक class है — जैसे एक design या blueprint।
# my_car एक object है — जो उस blueprint से बना असली car instance है।
# __init__() एक constructor है — जो हर बार नया object बनाते समय अपने आप चलता है।




# 🧩 OOP Core Concepts (4 Pillars)

# We’ll go deep into each one later, but here’s an overview:-
# | Concept           | English Explanation                                    | हिन्दी Explanation                | Example                                                     |
# | ----------------- | ------------------------------------------------------ | --------------------------------- | ----------------------------------------------------------- |
# | **Encapsulation** | Binding data & methods inside a class                  | Data और function को एक जगह बाँधना | Car class में brand, color और start() method                |
# | **Abstraction**   | Showing only necessary details                         | ज़रूरी चीज़ें दिखाना, बाकी छिपाना | Driver सिर्फ start() दबाता है, अंदर engine logic नहीं जानता |
# | **Inheritance**   | One class inherits properties from another             | एक class दूसरी से गुण लेती है     | ElectricCar inherits from Car                               |
# | **Polymorphism**  | One function behaves differently for different objects | एक function का अलग-अलग रूप        | accelerate() का behavior अलग-अलग वाहनों के लिए              |
