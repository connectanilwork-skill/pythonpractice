num = int(input("Which table? "))
up_to = int(input("Up to? "))
total = 0
for i in range(1, up_to + 1):
    answer = num * i
    print(f"{num} x {i} = {answer}")
    total += answer
print("Total:", total)

# Print backwards
for i in range(up_to, 0, -1):

    answer = num * i

    # Skip even answers
    if answer % 2 == 0:
        continue

    print(f"{num} x {i} = {answer}")

    total += answer

print("Total:", total)


# Which table? 5   Up to? 3
# 5 x 1 = 5   
# 5 x 2 = 10   5 x 3 = 15
# Total: 30
# Your turn: 1. print it backwards (step -1)
# 2. skip the even answers with continue

































# for i in range(5):
#     print(i)

# print(list(range(5))) 




# total = 0
# for price in prices:
#     total += price      
# # total = total + price
# print(total)
# print(f"Added {price}, total {total}")
# print(f"Bill: Rs. {total}")





# menu = {"tea": 20, "coffee": 50, "momo": 150}
# for item, price in menu.items():
#     print(f"{item}: Rs. {price}")





# for n in range(1, 4):
#     print(n * 10)
# print("---")
# total = 0
# for price in [20, 50, 30]:
#     total += price
# print("Total:", total)
# for letter in "Hi":
#     print(letter)




# count = 1
# while count <=5:
#     print(count)
#     count +=1

# print("Done!")






# tasks = []
# task = input("Add a task (or quit): ")
# while task != "quit":
#     tasks.append(task)
#     task = input("Add a task (or quit): ")
# print("Your tasks:", tasks)






# pin = "1234"
# tries = 0
# while tries < 3:
#     guess = input("Enter pin:")
#     tries +=1
#     if guess == pin:
#         print("Welcome!")
#         break
#     print("Wrong PIN")
# else:
#     print("card blocked")






# quick_control.py
# for n in range(1, 10):
#     if n % 2 == 0:
#         continue
#     if n > 8:
#         break
#     print(n)
# for i in range(1, 6):
#     print("*" * i)