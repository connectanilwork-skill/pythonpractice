contacts = {"Ram" : "9801111111",
            "Sita" : "9802222222"}

name = input ("New contact name: ")
phone = input("Phone number: ")
contacts[name] = phone
print("All contacts:", contacts)
print("Total:", len(contacts))
find= input("Search a name: ")
result = contacts.get(find, "Not found")
print("Number:" , result)
remove_name = input("Enter name to remove: ")

result = contacts.pop(remove_name, "Contact not found")

print("Removed:", result)
print("Updated contacts:", contacts)