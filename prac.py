# menu = {"momo": 150, "chowmein": 120,"tea": 30, "lassi": 80, "pizza": 450}

# print("--- Cheapest first ---")
# by_price = sorted(menu.items(),key=lambda x: x[1])
# for item, price in by_price:
#     print(f"{item}: Rs. {price}")
# cheap = filter(lambda x: x[1] < 100, menu.items())
# print("Under Rs. 100:", list(cheap))

# prices = list(menu.values())
# new_prices = list(map(lambda p: p + 10, prices))
# print("New prices:", new_prices)
# top = max(menu.items(), key=lambda x: x[1])
# print("Costliest:", top)
# print(prices)
# total = sum(prices)
# print("Total of all prices:", total)

# budget = int(input("Enter your budget:"))
# affordable = list(filter(lambda price: price <= budget, prices))
# print("Items you can afford:", affordable)






# print("Ram", "Sita", "Hari")
# print("Ram", "Sita", "Hari", sep=",   ")


# for i in range(1, 6):
#     print(i, end=" ")

# price = 99.5
# if isinstance(price, float):
#     print("This price has paisa")



print("a", "b", "c", sep="")
print(int("7") + int(3.9))
print(str(5) + str(5))
print(float(4))
print(bool(" "))
print(len(set("hello")))
print(int("ten"))


# def box(word, symbol="#"):
#     line = symbol * (len(word) + 4)
#     print(line)
#     print(f"{symbol} {word} {symbol}")
#     print(line)
# box("Nepal")
# box("Hi", "*")
# box(symbol="+", word="Python")



# def greet(name):
#     print(f"Namaste, {name}!")
# def add_vat(amount):
#     return amount + amount * 13 / 100