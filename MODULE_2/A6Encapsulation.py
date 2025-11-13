# 🔹 1️⃣ What Is Encapsulation?
# Encapsulation means binding data and methods into a single unit (class) —
# and restricting direct access to some parts of an object’s data.
# In other words, you hide the internal details (data) from the outside world and only expose what is necessary using methods.

# 💬 In simple words:
# It’s about protecting the data inside a class and controlling how it’s accessed or modified

# Encapsulation का मतलब होता है data और functions को एक साथ रखना और उसे direct access से protect करना।



# 🧩 2️⃣ Why We Need Encapsulation
# Imagine a class BankAccount —
# you wouldn’t want anyone to change the account balance directly like:

# account.balance = -1000  # ❌ unsafe
# So we “encapsulate” that data —
# and allow only specific methods (like deposit/withdraw) to modify it safely.



# ⚙️ 3️⃣ How It Works in Python
# In Python, encapsulation is done using:

# Public Members → Accessible everywhere
# Protected Members → Indicated by _ (single underscore)
# Private Members → Indicated by __ (double underscore)




# 🧩 Example 1 — Public Members (default)

"""class A:
    def __init__(self , name , rollno):
        self.name = name
        self.rollno = rollno
    
s = A("Mohit" , 21)
print(s.name)
print(s.rollno)"""

# 💬 Everyone can access public members freely.




