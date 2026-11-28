def filter_passed(students,pass_mark=60):
    """Filter students who passed based on the pass mark."""
    names=[]
    for name,mark in students.items():
        if mark>=pass_mark:
            names.append(name)

    return names

students = {"Ali": 45, "Sara": 78, "Ahmed": 52, "Hina": 90}
print(filter_passed(students))