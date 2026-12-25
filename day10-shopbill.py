
# 02_shopping_bill.py

def bill_total(prices, discount=0):
    total = sum(prices)
    off = total * discount / 100
    return round(total - off, 2)


items = ["rice", "oil", "sugar", "tea"]
prices = [1200, 350, 140, 260]

# Print items with numbering and prices
# for item, price in zip(items, prices):
#     print(f"{item}: Rs. {price}")
for item, price in zip(items,prices):
    print(f"{item}:Rs . {price}")

    
# combine enumerate and zip
for number, (item, price) in enumerate(zip(items, prices), start=1):
    print(f"{number}. {item}: Rs. {price}")

# Calculate bill
print(f"Total: Rs. {bill_total(prices)}")
print(f"10% off: Rs. {bill_total(prices, 10)}")

# Find costliest and cheapest prices
print(f"Costliest price: Rs. {max(prices)}")
print(f"Cheapest price: Rs. {min(prices)}")


for number, item in enumerate(items, start=1):
    print(number, item)