#Exercise 1

class Mobile:
    def __init__(self,brand,model,price):
        self.brand = brand
        self.model = model
        self.price = price
    def show(self):
        print(f"{self.brand} {self.model}: RS {self.price}")

mobile1 = Mobile("Samsung","A15",45000)
mobile1.show()
mobile2 = Mobile("Apple","Iphone 14",150000)
mobile2.show()
mobile3 = Mobile("OnePlus","Nord 2",35000)
mobile3.show()