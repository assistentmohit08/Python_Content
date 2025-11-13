"""We want to simulate how a real bank system works — every user (customer) has an account, with a balance and transactions.
We’ll use OOP to structure it properly."""


# 🧱 Step 2: Plan (Approach)
"""| Step | Feature            | Concept Used       |
| ---- | ------------------ | ------------------ |
| 1    | Account creation   | Class, Constructor |
| 2    | Deposit/Withdraw   | Methods            |
| 3    | Balance check      | Encapsulation      |
| 4    | File saving        | File Handling      |
| 5    | Exception handling | try-except blocks  |
"""

"""
class BankAccount:
    def __init__(self , name , balance = 0):
        self.name = name 
        self.__balance = balance #private variable 

    def deposite(self , amount):
        if amount > 0:
            self.__balance += amount 
            print(f"{amount} deposite successfully !")
        else:
            print("Invalid deposite amount !")
    
    def withdraw(self , amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"{amount} withdraw successfully !")
        
    def display_balance(self):
        print(f"Account holder name : {self.name}")
        print(f"Current Balance : {self.__balance}")

# 
acc1 = BankAccount("Mohit" , 1000)
acc1.display_balance()

acc1.deposite(5500)
acc1.withdraw(1000)
acc1.display_balance()"""


class BankAccount:
    def __init__(self, name, balance=0):
        self.name = name
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"💰 {amount} deposited successfully!")
            self.save_account()
        else:
            print("❌ Invalid deposit amount!")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"💸 {amount} withdrawn successfully!")
            self.save_account()
        else:
            print("❌ Insufficient balance or invalid amount!")

    def display_balance(self):
        print(f"🏦 Account Holder: {self.name}")
        print(f"💵 Current Balance: {self.__balance}")

    def save_account(self):
        with open("E:/TECHNICAL/PYTHHON/COURSE PYTHON/MODULE_2/A38BankAccount.txt", "a") as f:
            f.write(f"{self.name},{self.__balance}\n")

acc1 = BankAccount("Mohit", 1000)
acc1.display_balance()

acc1.deposit(500)
acc1.withdraw(200)
acc1.display_balance()
