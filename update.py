import sqlite3

connection = sqlite3.connect("student_database.db")

cursor = connection.cursor()

roll_no = int(input("Enter roll number to update: "))

new_department = input("Enter new department: ")
new_semester = int(input("Enter new semester: "))

cursor.execute("""
UPDATE students
SET department = ?, semester = ?
WHERE roll_no = ?
""", (
    new_department,
    new_semester,
    roll_no
))

connection.commit()

print("Student updated successfully")

connection.close()