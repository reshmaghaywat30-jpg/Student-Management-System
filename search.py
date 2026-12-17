import sqlite3

connection = sqlite3.connect("student_database.db")

cursor = connection.cursor()
roll_no = int(input("Enter roll number: "))
cursor.execute("""
SELECT * FROM students
WHERE roll_no = ?
""", (roll_no,))

student = cursor.fetchone()

if student:
    print("Student Found")
    print("ID:", student[0])
    print("Roll No:", student[1])
    print("Name:", student[2])
    print("Department:", student[3])
    print("Semester:", student[4])
    print("Contact:", student[5])
else:
    print("Student not found")

cursor.execute("""
SELECT * FROM marks
WHERE roll_no = ?
""", (roll_no,))

marks = cursor.fetchone()

if marks:
    print()
    print("Marks Details")
    print("Python:", marks[2])
    print("Java:", marks[3])
    print("DBMS:", marks[4])
    print("Maths:", marks[5])
    print("Computer:", marks[6])
else:
    print("Marks not found")

total = marks[2] + marks[3] + marks[4] + marks[5] + marks[6]

percentage = total / 5

print("Total:", total)
print("Percentage:", percentage)

if percentage >= 75:
    grade = "A"
elif percentage >= 60:
    grade = "B"
elif percentage >= 50:
    grade = "C"
elif percentage >= 35:
    grade = "D"
else:
    grade = "F"

print("Grade:", grade)

if percentage >= 35:
    print("Result: PASS")
else:
    print("Result: FAIL")