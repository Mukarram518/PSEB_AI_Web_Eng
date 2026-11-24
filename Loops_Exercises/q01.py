marks=[78,45,92,33,67,88]
Passed=0
for i in marks:
    if i>=40:
        print(i,"is pass")
        Passed+=1
    else:
        print(i,"is fail")
print("Total passed students:",Passed)
