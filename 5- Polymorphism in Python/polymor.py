class Payment:
    def __init__(self,amount):
        self.amount = amount

    def pay(self):
        print("Processing Payment of",self.amount)

class CreditCardPayment(Payment):
    def pay(self):
        print(f"Credit Card Payment of {self.amount} : +2% PF")

class JazzCash(Payment):
    def pay(self):
        print(f"Jazzcash Payment of {self.amount} With 0% Fee")

p1 = CreditCardPayment(100)
p1.pay()

p2 = JazzCash(800)
p2.pay()