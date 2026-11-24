products=[("Laptop",150000,3),("Mouse",2500,0),("Keyboard",5000,12),("Monitor",45000,2)]
total_stock=0
for product in products:
    name,price,quantity=product
    total_stock+=price*quantity
    if quantity==0:
        print(f"{name} is out of stock")
    elif quantity>1 and quantity<5:
        print(f"{name} is low in stock")
print("Total stock value:",total_stock)