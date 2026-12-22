class Payment:
    def __init__(self,amount):
        self.amount = amount

    def pay(self):
        print("Processing Payment of",self.amount)

class CreditCardPayment(Payment):
    pass

class JazzCash(Payment):
    pass

p1 = CreditCardPayment(100)
p1.pay()

p2 = JazzCash(800)
p2.pay()