#! /usr/bin/python3
"""
1.Write a Python class BankAccount that manages a simple bank account with the following features:
Requirements:
•	Initialize with account number, holder name, and initial balance (default 0)
•	Implement deposit(amount) method that adds money (must be positive)
•	Implement withdraw(amount) method that removes money (check sufficient balance)
•	Implement get_balance() method to return current balance
•	Implement transfer(amount, target_account) to transfer money to another account
•	Maintain transaction history (list of all transactions with type, amount, and timestamp)
•	Implement __str__() for readable representation
"""
import time
class BankAccount:
    def __init__(self, acc_no, holder_name):
        self.acc_no = acc_no
        self.holder_name = holder_name
        self.balance = 0
        self.history = []

    def deposit(self, amount):
        if(amount > 0):
            self.balance += amount
            self.history.append(("Credited", amount, time.strftime("%H:%M:%S", time.localtime())))
        else:
            print("Entered amount is negative")

    def withdraw(self, amount):
        if(amount <= self.balance):
            self.balance -= amount
            self.history.append(("Debited", amount, time.strftime("%H:%M:%S", time.localtime())))
        else:
            print("Insufficient balance")

    def get_balance(self):
        return(self.balance)

    def transfer(self, amount, target_account):
        print(target_account)
        if(amount <= self.balance):
            self.withdraw(amount)
            target_account.deposit(amount)
        else:
            print("Insufficient balance")

    def __str__(self):
        return f"\nAccount number: {self.acc_no}\nAccount holder: {self.holder_name}\nBalance: {self.balance}\n"

    def get_history(self):
        return(self.history)


acc1 = BankAccount(82694849268, "Aaron")
print("After creation: ", acc1)
acc1.deposit(20000)
print("After deposit: ", acc1)
acc1.withdraw(5000)
print("After withdraw: ", acc1)
acc1_balance = acc1.get_balance()
print("Balance of acc1: ", acc1_balance)

acc2 = BankAccount(10793759324, "Dilon")
print("\nAfter creation: ", acc2)
acc2.withdraw(10000)
print("After withdraw: ", acc2)

acc1.transfer(10000, acc2)
print("After Transfering from acc1 to acc2")
print("Info of acc1: ", acc1)
print("Info of acc2: ", acc2)

print("Statement of acc1: ", acc1.get_history())
print("Statement of acc2: ", acc2.get_history())
