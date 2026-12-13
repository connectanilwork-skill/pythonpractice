cart = [
["Bread", 60, 2],
["Milk", 120, 1],
["Eggs", 15, 12],
]
name, price, qty = cart[0]
bread = price * qty
print(f"{name}: Rs. {bread}") 

name, price, qty = cart[1]
milk = price * qty
print(f"{name}: Rs. {milk}")     

name, price, qty = cart[2]
eggs = price * qty
print(f"{name}: Rs. {eggs}")

grand_total = bread+ milk + eggs
print(grand_total)