Students={"Ali":85,"Sara":92,"Ahmed":76,"Hina":58,"Bilal":64}
mark=0
print(len(Students))
for student, marks in Students.items():
    if marks>=80:
        print(student," A grade")
    elif marks>=70 and marks<=79:
        print(student," B grade")
    elif marks>=60 and marks<=69:
        print(student," C grade")
    else:
        print(student," F grade")
    mark+=marks
print("Total marks of all students:",mark/len(Students))