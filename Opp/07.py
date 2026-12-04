#Exercise 7

class Employee:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
    def salary(self):
        return self.salary
    def show(self):
        print(f"Employee Name: {self.name}, Salary: {self.salary}")

class Manager(Employee):
    def bonus(self):
        return self.salary*0.1

zain=Employee("Zain",40000)
zain.show()
ali=Manager("Ali",50000)
ali.show()



    