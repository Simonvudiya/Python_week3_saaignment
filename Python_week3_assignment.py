#1
def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        return price - discount_amount
    else:
        return price
#2

def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        return price - discount_amount
    else:
        return price

# Get user input and print result
price = float(input("Enter the price: "))
discount_percent = float(input("Enter the discount percent: "))
print(calculate_discount(price, discount_percent))
