class BankAccount:
    count = 0
    rate = 5

    def __init__(self, acc, balance):
        self._acc = acc
        self.__balance = balance
        self.history = []
        BankAccount.count += 1

    @staticmethod
    def validate(acc):
        return len(str(acc)) == 10

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.history.append("Deposited " + str(amount))

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            self.history.append("Withdrawn " + str(amount))
        else:
            print("Insufficient balance")

    def transfer(self, other, amount):
        if amount <= self.__balance and amount > 0:
            self.__balance -= amount
            other.__balance += amount
            self.history.append("Transferred " + str(amount))

    def show(self):
        print("Account:", self._acc, "Balance:", self.__balance)
        print("History:", self.history)

    @classmethod
    def update_rate(cls, rate):
        cls.rate = rate


accounts = {}

while True:
    print("\n1.Create 2.Deposit 3.Withdraw 4.Transfer 5.Show 6.Exit")
    ch = int(input("Choice: "))

    if ch == 1:
        acc = input("Account number: ")
        if BankAccount.validate(acc):
            accounts[acc] = BankAccount(acc, float(input("Initial balance: ")))

    elif ch == 2:
        acc = input("Account: ")
        accounts[acc].deposit(float(input("Amount: ")))

    elif ch == 3:
        acc = input("Account: ")
        accounts[acc].withdraw(float(input("Amount: ")))

    elif ch == 4:
        a, b = input("From account: "), input("To account: ")
        accounts[a].transfer(accounts[b], float(input("Amount: ")))

    elif ch == 5:
        for obj in accounts.values():
            obj.show()

    elif ch == 6:
        break