#Exercise 4

class Student:
    count=0
    def __init__(self):
        Student.count+=1

a=Student()
b=Student()
c=Student()
print("Total Students:",Student.count)
        
