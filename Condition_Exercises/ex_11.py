Inter_marks=int(input("Enter the marks of Inter: "))
Matric_marks=int(input("Enter the marks of Matric: "))
Entry_marks=int(input("Enter the marks of Entry Test: "))
inter_Percentage=Inter_marks/1100*100
matric_Percentage=Matric_marks/1000*100

if ((inter_Percentage>=50 and matric_Percentage>=60) or Entry_marks>=70):
    print("The student is eligible for admission")
else:
    print("The student is not eligible for admission")