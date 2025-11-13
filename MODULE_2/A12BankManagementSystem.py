"""🔹 Real-Life Analogy

Think of a real banking system like SBI or HDFC:

Every bank account has data (like name, balance).

You can deposit, withdraw, and check balance.

Different account types behave slightly differently (Savings, Current).

There are rules that every account must follow — like KYC verification or withdrawal limits.

Users shouldn’t be able to directly modify balance (it must be protected).

The system should allow extensibility (we can add more account types easily).

👉 This is where OOP makes the system organized, secure, and reusable."""


"""
🧩 STEP 1: Abstraction — define the “rulebook” (base class)

We’ll create an abstract class Account which defines what every bank account must have"""

from abc import ABC , abstractmethod

class Account(ABC):
    def __init__(self , holder_name , balance):
        self._holder_name = holder_name
        self._balance = balance

    @abstractmethod
    def deposit(self, amount):
        pass

    @abstractmethod
    def withdraw(self, amount):
        pass

    def show_balance(self):
        print(f"Account Holder: {self._holder_name}, Balance: ₹{self._balance}")

"""
Account class is abstract → can’t create its object directly.
It defines what every account must do: deposit, withdraw, and show balance.
_balance and _holder_name are protected —
user can’t directly access them, ensuring Encapsulation."""



"""🧩 STEP 2: Inheritance — create specific account types
We’ll create two subclasses:
SavingsAccount
CurrentAccount
Both will inherit from Account (so they must follow the same rules)."""


class SavingsAccount(Account):
    def deposit(self, amount):
        self._balance += amount
        print(f"₹{amount} deposited successfully in Savings Account.")

    def withdraw(self, amount):
        if amount > self._balance:
            print("Insufficient balance!")
        elif amount > 50000:
            print("Withdrawal limit exceeded for Savings Account (₹50,000 max).")
        else:
            self._balance -= amount
            print(f"₹{amount} withdrawn successfully from Savings Account.")

class CurrentAccount(Account):
    def deposit(self, amount):
        self._balance += amount
        print(f"₹{amount} deposited successfully in Current Account.")

    def withdraw(self, amount):
        if amount > self._balance:
            print("Insufficient balance!")
        else:
            self._balance -= amount
            print(f"₹{amount} withdrawn successfully from Current Account.")

"""यहाँ हमने दो subclasses बनाई हैं:

SavingsAccount → Limited withdrawal (₹50,000 max)

CurrentAccount → No withdrawal limit

दोनों Account class से inherit कर रहे हैं,
इसलिए दोनों को deposit() और withdraw() method ज़रूरी implement करने पड़ते हैं।

👉 यही Abstraction + Inheritance का combination है।"""

# 🧩 STEP 3: Polymorphism — common interface, different behavior
"""
Both SavingsAccount and CurrentAccount have the same method names (deposit, withdraw),
but they behave differently — that’s Polymorphism."""


accounts = [
    SavingsAccount("Mohit", 100000),
    CurrentAccount("Ravi", 50000)
]

for acc in accounts:
    acc.show_balance()
    acc.withdraw(60000)
    acc.deposit(5000)
    acc.show_balance()
    print("-" * 30)

# 🧩 STEP 4: Encapsulation — protect data from direct access

# If we try to directly access the balance like:

"""print(acc._balance)


It’s protected — accessible inside class but not meant for external modification.

To make it more secure, we can make it private:
self.__balance = balance


and then create a getter method like:
def get_balance(self):
    return self.__balance

his ensures the data is fully encapsulated —
user can’t modify balance directly, only through deposit/withdraw."""


# | Concept           | Where Used                                                | Purpose                             |
# | ----------------- | --------------------------------------------------------- | ----------------------------------- |
# | **Abstraction**   | Abstract class `Account`                                  | Defines rules for all account types |
# | **Encapsulation** | `_balance`, `_holder_name`                                | Hides sensitive data                |
# | **Inheritance**   | `SavingsAccount`, `CurrentAccount` inherit from `Account` | Code reuse                          |
# | **Polymorphism**  | `deposit()` and `withdraw()` behave differently           | Flexibility                         |
