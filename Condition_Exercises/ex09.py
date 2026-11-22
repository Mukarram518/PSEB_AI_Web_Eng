side_1=int(input("Enter the length of side 1: "))
side_2=int(input("Enter the length of the side 2: "))
side_3=int(input("Enter the length of the side 3: "))

side_plus=side_1+side_2
if side_plus>side_3:
    print("The triangle is valid")
    if side_1==side_2 and side_2==side_3:
        print("The triangle is equilateral")
    elif side_1==side_2 or side_2==side_3 or side_1==side_3:
        print("The triangle is isosceles")
    else:
        print("The triangle is scalene")
else:
    print("The triangle is not valid")