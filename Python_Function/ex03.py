def total_price(price, quantity=1):
    """Calculate the total price based on price and quantity."""
    return price * quantity
total = total_price(250,4)
print(total)

total = total_price(250)
print(total)