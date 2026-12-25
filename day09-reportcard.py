def get_grade(mark):
    if mark >= 80:
        return "A"
    if mark >= 60:
        return "B"
    if mark >= 40:
        return "C"
    else:
         return "F"

marks = {"Ram": 78 ,"Sita" : 92, "Hari": 35}
for name,mark in marks.items():
    grade = get_grade(mark)
    print(f"{name}:{mark} -> {grade}")
avg = (sum(marks.values())/len(marks))
print(avg)