text = input("Marks with spaces: ")
marks = []
for part in text.split():
    marks.append(int(part))
print("marks Entered:", marks)
average = round(sum(marks) / len(marks), 2)
print(f"Students: {len(marks)}")
print(f"Highest:  {max(marks)}")
print(f"Lowest:   {min(marks)}")
print(f"Total:    {sum(marks)}")
print(f"Average:  {average}")
print("Descending order:", sorted(marks, reverse=True))


# Your turn 1: Count students who passed (40 or more)
passed = sum(1 for mark in marks if mark >= 40)
print("Passed:", passed)

# Your turn 2: Check whether everyone passed
if all(mark >= 40 for mark in marks):
    print("Everyone passed!")
else:
    print("Everyone Not-passed!")