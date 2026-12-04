#Exercise 3

class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def average(self):
        return round(sum(self.marks)/len(self.marks), 2)
    def grade(self):
        avg=self.average()
        if avg>=80:
            return "A"
        elif avg>=70 and avg<=79:
            return "B"
        elif avg>=60 and avg<=69:
            return "C"
        else:
            return "F"
    def report(self):
        print(f"Name: {self.name}")
        print(f"Marks: {self.marks}")
        print(f"Average: {self.average()}")
        print(f"Grade: {self.grade()}")

student1 = Student("Alice",[85,90,78])
student1.report()
student2 = Student("Bob",[65,40,72])
student2.report()
    