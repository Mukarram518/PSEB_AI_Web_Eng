def class_report(records):
    Below_60=[]
    topper_name=""
    toppers_marks=0
    number_of_students=[]
    for record in records:
        name,marks=record
        if marks>toppers_marks:
            topper_name=name
            toppers_marks=marks
        if marks<60:
            Below_60.append(name)
        number_of_students.append(marks)
        
    average_marks=round(sum(number_of_students)/len(number_of_students), 2)
    return average_marks,topper_name,Below_60

print(class_report([("Ali", 85), ("Sara", 92), ("Ahmed", 58)]))
