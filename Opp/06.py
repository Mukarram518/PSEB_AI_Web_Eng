#Exercise 6

class Temperature:
    def __init__(self,celsius):
        self.__celsius=celsius
    def get_celsius(self):
        return self.__celsius
    def set_celsius(self,celsius):
        if celsius < -273.15:
            raise ValueError("Temperature cannot be below absolute zero (-273.15°C)")
        self.__celsius=celsius
    
    def to_fahrenheit(self):
        return (self.__celsius * 9/5) + 32

temp=Temperature(25)
print("Celsius:",temp.get_celsius())
print("Fahrenheit:",temp.to_fahrenheit())

temp.set_celsius(-273.16)
print("Celsius after setting to 0:",temp.get_celsius())
print("Fahrenheit after setting to 0:",temp.to_fahrenheit())
