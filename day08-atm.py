
balance = 1000
correct_pin = "1234"
tries = 0

# Step 1: PIN verification (3 attempts)
while tries < 3:

    pin = input("Enter your PIN: ")

    if pin == correct_pin:
        print("Login successful!")
        break

    else:
        tries += 1
        print("Incorrect PIN!")

else:
    print("Too many incorrect attempts. Account locked.")

# Step 2: ATM menu (only after successful PIN)
if tries < 3:

    while True:

        print("\n===== ATM MENU =====")
        print(f"Balance: Rs. {balance}")

        choice = input("1 Add  2 Take  3 Exit: ")

        if choice == "1":
            deposit = int(input("Deposit: Rs. "))
            
            if deposit > 0:
                balance += deposit
                print("Deposit successful!")
            else:
                print("Enter a valid amount.")

        elif choice == "2":
            amount = int(input("Withdraw: Rs. "))

            if amount <= 0:
                print("Enter a valid amount.")

            elif amount > balance:
                print("Not enough money!")

            else:
                balance -= amount
                print("Withdrawal successful!")

        elif choice == "3":
            print("Thank you! Bye.")
            break

        else:
            print("Choose 1 to 3")
