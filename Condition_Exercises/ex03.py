student_marks = int(input("Enter your marks: "))

if student_marks <0 or student_marks >100:
    print("Invalid marks")  
elif student_marks >= 40:
    print("Passed")
else:
    print("Failed")
   