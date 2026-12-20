# secret = 42
# tries = 0
# while tries < 7:
#     guess = int(input("Guess (1 to 100): "))
#     tries += 1
#     if guess == secret:
#         print(f"Correct! {tries} tries")
#         break
#     elif guess < secret:
#         print("Too low")
#     else:
#         print("Too high")
# else:
#     print(f"Sorry, it was {secret}")




import random

# Generate a random secret number
secret = random.randint(1, 100)

tries = 0

while tries < 3:

    guess = int(input("Guess (1 to 100): "))

    tries += 1

    if guess == secret:
        print(f"Correct! You guessed it in {tries} tries.")
        break

    elif guess < secret:
        print("Too low!")

    else:
        print("Too high!")

else:
    print(f"Sorry! You used all 3 tries. The number was {secret}.")
