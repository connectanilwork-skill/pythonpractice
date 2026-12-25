def add (a, b):
    return a + b

def sub (a, b):
    return a - b

def multiply (a, b):
    return a * b

def divide (a, b):
    if b==0:
        print("cannot divide by zero.")
    return a / b

# print (add (5 ,3))
# print(divide(5,0))


while True:
    op = input("Choose + -* / (q to quit): ")
    if op == "q":
        break
    x = float(input("First number: "))
    y = float(input("Second number: "))
    match op:
        case "+":
            print(add(x, y))
        case "-":
            print(sub(x, y))
        case "*":
            print(multiply(x, y))
        case "/":
            print(divide(x, y))
        case _:
            print("Unknown sign")