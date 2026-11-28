def split_bill(total,people,tip_percent=10):
    tip_amount=total*tip_percent/100
    total_amount=total+tip_amount
    amount_per_person=total_amount/people
    return round(amount_per_person,2)
bill_per_person=split_bill(3000,4)
print(bill_per_person)
bill_per_person=split_bill(2500,3,0)
print(bill_per_person)
