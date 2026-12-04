#Exercise 8

class Vehicle:
    def __init__(self,name,rent_per_day):
        self.name=name
        self.rent_per_day=rent_per_day

    def rent(self,days):
        return self.rent_per_day*days

class Car(Vehicle):
    def rent(self,days):
        base_rent=super().rent(days)
        if days>7:
            return base_rent*0.90
        return base_rent
class Bike(Vehicle):
    def rent(self,days):
        base_rent=super().rent(days)
        helmet_charge=200               # Rs. 200 helmet charge
        return base_rent+helmet_charge


car=Car("Toyota",2000)
bike=Bike("Honda",500) 

print(f"Car Rent for 5 days: {car.rent(8)}")
print(f"Bike Rent for 5 days: {bike.rent(5)}")