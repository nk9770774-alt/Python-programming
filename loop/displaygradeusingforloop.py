student_grades={
    "Rahul":"A",
    "Nitin":"C",
    "Vishal":"B",
    "Abhi":"A+",
    "Abhay":"D",
    "Nikhil":"B+"
}
for name,value in student_grades.items():
    print(name,":",value)
print()
for student in student_grades:
    print(student,":",student_grades[student])
