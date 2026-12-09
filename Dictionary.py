# contacts = {"Ram" : "9801111111",
#             "Sita" : "9802222222"}

# name = input ("New contact name: ")
# phone = input("Phone number: ")
# contacts[name] = phone
# print("All contacts:", contacts)
# print("Total:", len(contacts))
# find= input("Search a name: ")
# result = contacts.get(find, "Not found")
# print("Number:" , result)
# remove_name = input("Enter name to remove: ")

# result = contacts.pop(remove_name, "Contact not found")

# print("Removed:", result)
# print("Updated contacts:", contacts)


prices = {"tea" :20, "coffee":50, "samosa":25}
prices["momo"]= 150
print("Menu:", prices)

item = input("What do you want:")
qty = int(input("How many?:"))

price = prices.get(item, 0)
print("Price of one is: Rs.", price)
print("Total bill: Rs.", price*qty)

cheapest = min(prices.values())

print("Cheapest price:", cheapest)

print(min(prices.value()))


costliest = max(prices.values())
print("Costliest price is;", costliest)

sort_prices = sorted(prices)
print("SOrted:", sort_prices)