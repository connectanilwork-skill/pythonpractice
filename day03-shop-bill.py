item = input("Item name:")
price = float (input ("price: "))
Quantity = int(input("Quantity: "))

subtotal = price * Quantity
VAT = subtotal * 13 / 100

print(f"Item: {item}")
print(f"Subtotal is :{subtotal}")
print("VAT (13%):", round(VAT, 2))
print(f"Total is: {subtotal+VAT}")