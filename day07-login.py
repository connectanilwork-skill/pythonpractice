users = {"ram": "ram123", "sita":"sita456"}
name = input("Username:").strip().lower()
password = input("Password: ")
users["hari"] = "hari789"
if name not in users:
    print("User not found.")
elif not password:
    print("Password missing")
elif users[name] == password:
    print(f"Welcome, {name.title()}!")
else:
    print("Wrong password")

# print(users)

