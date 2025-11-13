# Encapsulation means wrapping up data and the functions (methods) that work on that data into a single unit, called a class.
    
# And — we also restrict direct access to some parts of the object to protect data.

# Encapsulation का मतलब होता है —
# डेटा और उस पर काम करने वाले functions को एक ही जगह पर बांधना (यानि एक class में रखना)

# और कुछ data को सीधे access करने से रोकना ताकि कोई गलती या गलत बदलाव न हो सके।

# सीधा मतलब:

# डेटा को छुपाना (hide करना) और केवल method के जरिए उसे use या change करना।



# Why We Use Encapsulation?

# Protect important data from being changed by mistake.
# Control how data is read or modified.
# Keep code clean and easy to maintain.

# हमारा important data गलती से change न हो जाए।
# Data को पढ़ने या बदलने का control हमारे हाथ में रहे।
# Code साफ-सुथरा और maintain करना आसान रहे।




# Real-Life Example (Easy to Visualize)


# In a bank, your balance is private — no one can change it directly.

# If you want to deposit or withdraw money, you must go through the bank’s system.

# Similarly, in programming:
# You make the balance variable private (hidden).
# You create functions like deposit() and withdraw() to change it safely



# example
class BankAccount:
    def __init__(self , name , balance):
        self.name =name #public 
        self.__balance = balance #private variable (__balance) only acces by class 
    
    # getter method 
    def get_balance(self):
        return self.__balance
    
    # setter method
    def deposite(self , amount):
        if amount >= 0:
            self.__balance += amount
            print(f"Deposited ₹{amount} successfully ")
        else:
            print("Invalide Deposite !")
        
    # another setter method
    def withdraw(self , amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdraw ₹ {amount} Succesfully")
        else :
            print("Insufficient balance and invalid amount ")


# Understanding the Code Step by Step

# 1️⃣ self.__balance
# The __ (double underscore) before balance makes it private.
# Means → outside the class, we cannot directly access this variable.
# 2️⃣ Getter Method → get_balance()
# This method helps us read the value safely.
# We don’t open the data directly — we ask the class to tell us.
# 3️⃣ Setter Methods → deposit() and withdraw()
# These help us change the balance safely.
# They check if the operation is valid (for example, deposit must be positive).

# How to Use It

# create an object 
account = BankAccount("Mohit "  , 5000)

# accessing public variable
print(account.name) #works fine ( public ) 

# accessing private variable
"""print(account.__balance)"""

# correct way to access private variable 
print(account.get_balance())

# deposite
account.deposite(1000)
print("after deposite balance is ",account.get_balance())
account.withdraw(500)
print("after withdrawing balance is " , account.get_balance())



# 🧱 Step 8: Access Types (Very Important for Interview)
# | Access Type | Example          | Meaning                                           | Access Allowed     |
# | ----------- | ---------------- | ------------------------------------------------- | ------------------ |
# | Public      | `self.name`      | Everyone can access                               | ✅ Yes              |
# | Protected   | `self._age`      | Intended for child classes (but still accessible) | ⚠️ Not recommended |
# | Private     | `self.__balance` | Hidden from outside                               | ❌ No direct access |




# Why It’s Useful
# Security — important data can’t be misused.

# Control — you can check before changing data.

# Flexibility — you can change internal logic without affecting other code.




# Real-Life Example in Project
# Example 1: Login System 🔐

# Passwords are private (not shown or changed directly).

# We use functions like login() or reset_password() to interact.

# Example 2: Game Player 🎮

# Player’s score and health are private.

# You use increase_score() or take_damage() functions to change them safely.

# Example 3: Hospital System 🏥

# Patient’s medical history is private.

# Only authorized functions can access or update it.




# How to Explain in Interview (Sample Answer)
# Encapsulation is one of the main OOP pillars.
# It means wrapping data and methods into a single unit (class) and hiding internal details from direct access.
# This protects data and gives controlled access using methods like getters and setters.

# For example, in a BankAccount class, I make the balance private and provide deposit and withdraw methods.
# So, the balance can’t be modified directly — it can only be changed in a safe, validated way.”

# Encapsulation का मतलब है data को hide करना और उसे access करने के लिए सिर्फ class के method देना — जैसे bank balance को सिर्फ deposit या withdraw function से ही बदल सकते हैं।

# | Concept       | Meaning                | Example         | Access     |
# | ------------- | ---------------------- | --------------- | ---------- |
# | Encapsulation | Binding data + methods | Bank Account    | Class only |
# | Data Hiding   | Protecting data        | `__balance`     | Private    |
# | Getter        | Read data safely       | `get_balance()` | Yes        |
# | Setter        | Change data safely     | `deposit()`     | Yes        |


# Encapsulation means “data hiding and controlled access.”
# We use it to keep data safe and modify it only through methods.
# In Python, we use double underscores (__) for private variables and define getter/setter methods.
# Example: BankAccount → __balance, with deposit() and withdraw() methods.