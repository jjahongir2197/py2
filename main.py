class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Deposited:", amount)

    def withdraw(self, amount):
        if amount > self.balance:
            print("Not enough money!")
        else:
            self.balance -= amount
            print("Withdrawn:", amount)

    def show_balance(self):
        print(self.owner, "balance:", self.balance)


acc = BankAccount("Ali", 1000)

acc.deposit(500)
acc.withdraw(300)
acc.withdraw(2000)

acc.show_balance()
