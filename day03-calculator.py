num1 =float(input("Enter first number:"))
num2 =float(input("Enter second number:"))
print("1 Add \n 2 Subtract \n 3 Multiply \n 4 Divide \n 5 Remainder")
choice = int(input("Choose:"))
match choice:
    case 1:
        print(round(num1 + num2, 2))
    case 2:
        print(round(num1 - num2, 2))
    case 3:
        print(round(num1 * num2, 2))
    case 4:
        if(num2 !=0):
            print("Result:",(round(num1 / num2, 2)))
        else:
            print("cannot divide by ZERO")
    case 5:
        if num2 !=0:
            print("Result:", round(num1 % num2, 2))
        else:
            print("Zero is not allowed")
    case _:
        print("Invalid choice! Please choose between 1 and 5.")