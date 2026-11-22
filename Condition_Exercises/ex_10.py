balance=int(input("Enter your account balance: "))
package=int(input("Enter your package price: "))
if balance>=package:
    print("package activated")

else:
    print(f"You cannot buy this package, you need {package-balance} more rupees")