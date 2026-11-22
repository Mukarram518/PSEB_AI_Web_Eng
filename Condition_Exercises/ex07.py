bill=int(input("Enter the bill amount: "))

if bill>=5000:
    discount=bill*0.10
    final_bill=bill-discount
    print(f"Bill amount: {bill}, Discount: {discount}, Final bill: {final_bill}")
elif bill>=2000 and bill<5000:
    discount=bill*0.05
    final_bill=bill-discount
    print(f"Bill amount: {bill}, Discount: {discount}, Final bill: {final_bill}")
else:
    print(f"Bill amount: {bill}, No discount applied, Final bill: {bill}")