
menu = {"tea": 20, "coffee": 50, "momo": 150}

print("===== TEA SHOP MENU =====")
print("Menu:", menu)

item = input("Your order: ").strip().lower()

if item in menu:
    qty = int(input("How many? "))

    total = menu[item] * qty

    print(f"Subtotal: Rs. {total}")

    # Discount calculation
    if total >= 500:
        discount = total * 10 / 100

    elif total >= 200:
        discount = total * 5 / 100

    else:
        discount = 0

    # Final bill
    final_bill = total - discount

    print(f"Discount: Rs. {discount}")
    print(f"Final Bill: Rs. {final_bill}")

else:
    print("Sorry, we don't have that.")
