import sqlite3
connection = sqlite3.connect("student_database.db")

cursor = connection.cursor()

roll_no = int(input("Enter roll number to delete: "))

cursor.execute("""
SELECT name FROM students
WHERE roll_no = ?
""", (roll_no,))

student = cursor.fetchone()

if student:
    print("Student Found:", student[0])
else:
    print("Student not found")

if student:
    choice = input("Do you want to delete this student? (yes/no): ")

    if choice.lower() == "yes":
        cursor.execute("""
        DELETE FROM students
        WHERE roll_no = ?
        """, (roll_no,))

        connection.commit()

        print("Student deleted successfully")
    else:
        print("Delete cancelled")
else:
    print("Student not found")




connection.close()