SUBJECTS=("English","Maths","Computer")
def get_marks(subject):
    while True:
        try:
            marks=int(input(f"Enter marks for {subject}: "))
            if marks<0 or marks>100:
                raise ValueError("Marks should be between 0 and 100.")
            return marks
        except ValueError as e:
            print(e)
    
def calculate_result(marks):
    total=sum(marks)
    percentage=(total/(len(marks))*100)*100
    grade=""
    Result=""
    if percentage>=80:
        grade="A"
    elif percentage>=70 and percentage<=79.99:
        grade="B"
    elif percentage>=60 and percentage<=69.99:
        grade="C"
    elif percentage>=50 and percentage<=59.99:
        grade="D"
    else:
        grade="F"
    if grade=="F":
        Result="Fail"
    else:
        Result="Pass"
    rounded_percentage=round(percentage,2)
    return total, rounded_percentage, grade,Result




number_of_students=int(input("Enter number of students: "))
Results=[]
for i in range(number_of_students):
    print(f"Student {i+1}:")
    name=input("Enter student name: ").title()
    Eng_marks=get_marks(SUBJECTS[0])
    Math_marks=get_marks(SUBJECTS[1])
    comp_marks=get_marks(SUBJECTS[2])
    marks=(Eng_marks,Math_marks,comp_marks)
    total, percentage, grade,Result=calculate_result(marks)
    Results.append((name, Eng_marks, Math_marks, comp_marks, total, percentage, grade,Result))


Topper_percentage=0
Class_average=0
Topper_name=""
for result in Results:
    name, Eng_marks, Math_marks, comp_marks, total, percentage, grade,Result=result
    if percentage>Topper_percentage:
        Topper_percentage=percentage
        Topper_name=name
    print("\n------ Student Report Card ------\n")
    print(f"Name: {name}")
    print(f"English Marks: {Eng_marks}")
    print(f"Maths Marks: {Math_marks}")
    print(f"Computer Marks: {comp_marks}")
    print(f"Total Marks: {total} ")
    print(f"Percentage: {percentage}%")
    print(f"Grade: {grade}")
    print(f"Result: {Result}")
    print("-------------------------")

print(f"\nTopper: {Topper_name} with {Topper_percentage}%")

for  result in Results:
    Class_average+=result[5]
class_average=Class_average/len(Results)
print(f"Class Average: {round(class_average,2)}%")
print(Results)

