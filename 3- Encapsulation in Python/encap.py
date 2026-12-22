class BankAccount:
    def __init__(self, name, balance,accNo):
        self.name = name # public
        self._accNo = accNo # protected
        self.__balance = balance # private
        self.__balance = balance # private
    
    def deposit(self ,amount):
        if amount > 0:
            self.__balance += amount
    
    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
        else:
            print("Invalid Withdram")
    
    def get_balance(self):
        return self.__balance

acc1 = BankAccount("Zaeem",9000)
print(f"Before {acc1.get_balance()}")
acc1.deposit(5000)
print(f"After Deposit {acc1.get_balance()}")
acc1.withdraw(2000)
print(f"After Withdrawl {acc1.get_balance()}")
# print(acc1.name, acc1.__balance)