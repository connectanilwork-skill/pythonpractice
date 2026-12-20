
name = input("Student name: ")

m = int(input("Maths: "))
s = int(input("Science: "))
e = int(input("English: "))

# Store marks in a dictionary
marks = {
    "maths": m,
    "science": s,
    "english": e
}

# Store report inside another dictionary
report = {
    "name": name,
    "marks": marks
}

# Print report card
print("\n===== REPORT CARD =====")
print("Name :", report["name"])
print("Marks:", report["marks"])

# Calculations
total = sum(marks.values())
average = round(total / len(marks), 1)
best = max(marks.values())

# Print results
print("Total:", total)
print("Average:", average)
print("Best Mark:", best)

# Bonus: Print only Maths mark
print("Maths Mark:", report["marks"]["maths"])
