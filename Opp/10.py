#Exercise 10

class Battery:
    def __init__(self):
        self.charge = 100

    def use(self, hours):
        self.charge = max(0, self.charge - hours * 20)

    def recharge(self):
        self.charge = 100


class Laptop:
    def __init__(self, brand):
        self.brand = brand
        self.battery = Battery()

    def work(self, hours):
        self.battery.use(hours)
        print(f"{self.brand} worked {hours} h, battery {self.battery.charge}%")
        if self.battery.charge < 20:
            print("Low battery! Please charge.")

    def plug_in(self):
        self.battery.recharge()
        print(f"{self.brand} charged to {self.battery.charge}%")


lap = Laptop("Dell")
lap.work(2)
lap.work(3)
lap.plug_in()