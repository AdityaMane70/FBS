# 2. Enter number of students from user. For those many students accept marks of 5
# subject marks from user and calculate percentage. Display all percentage and
# average percentage of students.

n = int(input("enter the number of students:"))

i = 1

total_percentage_of_students = 0
while i <= n:
    name = input("enter name of student:")
    total_marks = int(input("enter the total marks of subjects:"))
    obtained_marks = 0

    p = int(input("enter number of subjects:"))
    for a in range(1,p+1):
        subj = int(input("enter marks:"))
        obtained_marks += subj

    percentage = (obtained_marks/total_marks)*100

    print(f"percentage of {name} for {p} subjects is {percentage}\n")

    total_percentage_of_students += percentage

    i += 1

average = total_percentage_of_students / n

print(f"average percentage of {n} students is {average}")