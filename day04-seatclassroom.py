chart = [
["Empty", "Empty", "Empty", "Empty"],
["Empty", "Empty", "Empty", "Empty"],
["Empty", "Empty", "Empty", "Empty"],
]
name = input("Student name: ")
row = int(input("Row (0-2): "))
col = int(input("Seat (0-3): "))
chart[row][col] = name
print(chart[0])
print(chart[1])
print(chart[2])

empty = (
    chart[0].count("Empty")
    + chart[1].count("Empty")
    + chart[2].count("Empty")
)

print(f"\nEmpty seats: {empty}")