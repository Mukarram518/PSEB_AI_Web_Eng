prices=[450,1200,300,980,75]

Lowest=prices[0]
Highest=prices[0]

for i in prices:
    if i>Highest:
        Highest=i
    if i<Lowest :
        Lowest=i

print("Lowest price:",Lowest)
print("Highest price:",Highest)