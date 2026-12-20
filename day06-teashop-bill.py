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