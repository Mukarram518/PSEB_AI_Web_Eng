def grade(marks):
    if marks >= 80:
        return "A"
    elif marks >= 70 and marks<= 79:
        return "B"
    elif marks >= 60 and marks<= 69:
        return "C"
    else:
        return "F"

marks = int(input("Enter your marks: "))
print(f"Your grade is: {grade(marks)}")