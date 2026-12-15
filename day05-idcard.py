# Make a file 01_id_card.py. Ask for a name, age and city, and 
# pack them into a tuple. Unpack the tuple and print a neat ID 
# card. Your turn: make a tuple of 3 marks and print the 
# highest, lowest and total with max(), min() and sum(). Then 
# change the city using the list trick: list() → change → tuple().

# # quick_sets.py
# s = {3, 1, 3, 2, 1}
# print(len(s))
# s.add(4)
# print(sorted(s))
# print({1, 2} & {2, 3})
# print({1, 2} | {2, 3})
# s.remove(4)
# print(sorted(s))

name = input("Name:")
age = input("Age: ")
city = input("City: ")
card = (name ,age, city)
name, age, city = card

print("====== ID CARD ======")
print(f"Name : {name}")
print(f"Age  : {age}")
print(f"City : {city}")

marks = (20, 40, 80)
a,b,c = marks
print("\n====== MARKS ======")
print("Marks:", marks)
print("Highest marks:", max(marks))
print("Lowest marks :", min(marks))
print("Total marks  :", sum(marks))

# Step 6: Change city using list trick
card_list = list(card)  # Convert tuple into list
card_list[2] = input("\nEnter new city: ")  # Change city
card = tuple(card_list)  # Convert list back into tuple

print("\n====== UPDATED ID CARD ======")
print(f"Name : {card[0]}")
print(f"Age  : {card[1]}")
print(f"City : {card[2]}")