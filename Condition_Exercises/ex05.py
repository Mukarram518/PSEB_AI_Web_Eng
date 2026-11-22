Temp=float(input("Enter a temperature in Celsius: "))

if Temp<10:
    print("Cold,wear a jacket")
if Temp>=10 and Temp<=25:
    print("Pleasant")
if Temp>=26 and Temp<=35:
    print("Warm")
if Temp>35:
    print("very hot,stay hydrated")