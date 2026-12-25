
# Deposit function
def deposit(balance, amount):
    return balance + amount


# Withdraw function
def withdraw(balance, amount):
    if amount > balance:
        print("Not enough Money.")
        return balance
    return balance - amount


# Show menu and current balance
def show_menu(balance):
    print("\n===== ATM MENU =====")
    print(f"Current Balance: Rs. {balance}")
    print("1. Add Money")
    print("2. Take Money")
    print("3. Exit")


# Check PIN function
def check_pin(pin):
    correct_pin = "1234"

    if pin == correct_pin:
        return True
    else:
        return False


# Starting balance
balance = 1000
tries = 0

# PIN verification (3 attempts)
while tries < 3:
    pin = input("Enter your PIN: ")

    if check_pin(pin):
        print("Login successful!")
        break
    else:
        tries += 1
        print("Incorrect PIN!")

else:
    print("Account locked. Too many attempts.")


# ATM menu
if tries < 3:

    while True:

        show_menu(balance)

        choice = input("Choose (1-3): ")

        if choice == "1":
            amount = int(input("Deposit: "))

            if amount > 0:
                balance = deposit(balance, amount)
                print("Deposit successful!")
            else:
                print("Enter a valid amount.")

        elif choice == "2":
            amount = int(input("Withdraw: "))

            if amount > 0:
                balance = withdraw(balance, amount)
            else:
                print("Enter a valid amount.")

        elif choice == "3":
            print("Thank you! Bye!")
            print(f"Final Balance: Rs. {balance}")
            break

        else:
            print("Choose 1 to 3")





# while True:
#     print(f'Balance :{balance}')
#     choice = input("1 ADD 2 TAKE 3 EXIT:")
#     if choice == "3":
#         print("Thankyou!!!!!!! Bye!")
#         break
    
#     elif choice == "1":
#         amount = int(input("Enter Amount:"))
#         balance = deposit (balance, amount)
#     elif choice =="2":
#         amount = int(input("Enter Amount:"))
#         balance = withdraw (balance, amount)
#     else:
#         print("Choose 1 to 3")



# from chat GPT

# def deposit(balance, amount):
#     return balance + amount


# def withdraw(balance, amount):
#     if amount > balance:
#         print("Not enough Money.")
#         return balance

#     return balance - amount


# # Starting balance
# balance = 1000

# while True:
#     print(f"\nBalance: Rs. {balance}")

#     choice = input("1 ADD  2 TAKE  3 EXIT: ")

#     if choice == "3":
#         print("Thank you!!!! Bye!")
#         break

#     elif choice == "1":
#         amount = int(input("Enter Amount: "))
#         balance = deposit(balance, amount)

#     elif choice == "2":
#         amount = int(input("Enter Amount: "))
#         balance = withdraw(balance, amount)

#     else:
#         print("Choose 1 to 3")
