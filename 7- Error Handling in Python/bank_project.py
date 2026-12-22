class InsuffiecntError(Exception):
    pass

class BankAccount:
    def __init__(self,balance):
        self.balance = balance

    def withdraw(self, amount):
        if amount > self.balance:
            raise InsuffiecntError("Your Amount is Invalid, Please Try Again!")
        self.balance -= amount
        print("Amount Withdraw Successfully!")
    
try:
    acc = BankAccount(2000)
    acc.withdraw(300)
except InsuffiecntError as e:
    print("Transaction Is Failed!",e)