#Exercise 2

class Rectangle:
    def __init__(self,length,width):
        self.length=length
        self.width=width
    def area(self):
        return self.length * self.width
    def perimeter(self):
        return 2 * (self.length + self.width)
    def is_square(self):
        return self.length == self.width

test_rectangle = Rectangle(10, 4)
print("Area:", test_rectangle.area())
print("Perimeter:", test_rectangle.perimeter())
print("Is Square:", test_rectangle.is_square())
test_rectangle = Rectangle(5, 5)
print("Area:", test_rectangle.area())
print("Perimeter:", test_rectangle.perimeter())
print("Is Square:", test_rectangle.is_square())

