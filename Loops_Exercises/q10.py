students=[
    {"name":"Ali","marks":[80,70,90]},
    {"name":"Sara","marks":[95,88,92]}, 
    {"name":"Ahmed","marks":[55,62,48]}
]

topper_name=''
topper_average=0

for student in students:
    sum_marks=sum(student["marks"])
    average=sum_marks/len(student["marks"])

    if average>topper_average:
     topper_name=student["name"]
     topper_average=average

    if average>60:
        print(student["name"],"is pass","with average marks of",average)
        
    else:
        print(student["name"],"is fail","with average marks of",average)

print("Topper of the class is",topper_name,"with average marks of",topper_average)