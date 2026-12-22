class ShoppingCart:
    def __init__(self):
        self.__total_price = 0
    
    def add_item(self,price):
        self.__total_price += price
    
    def remove_item(self,price):
        if self.__total_price <= 0:
            print("Something Went Wrong")
        elif price <= 0:
            print("Invalid Price")
        elif price > self.__total_price:
            print("Your price is More Than Total Price")
        else:
            self.__total_price -= price

    
    def get_total(self):
        return self.__total_price
    
sc = ShoppingCart()
sc.add_item(100)
sc.remove_item(150)
print(sc.get_total())

    