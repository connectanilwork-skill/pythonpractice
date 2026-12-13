name= input("Enter Full Name:").strip().title()
date_of_birth = int(input("Enter Birth year:"))

age = 2026 - date_of_birth
is_long_name = len(name) > 10

print(f"NAME:{name.upper()}")
print(f"AGE : {age}")
print(f"long name is:{is_long_name}")
print(len(name))