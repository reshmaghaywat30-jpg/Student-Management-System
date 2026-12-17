import sqlite3

connection = sqlite3.connect("student_database.db")

cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS attendance (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    roll_no INTEGER,
    total_days INTEGER,
    present_days INTEGER
)
""")

connection.commit()

connection.close()

class Attendance:

    def __init__(self, roll_no, total_days, present_days):
        self.roll_no = roll_no
        self.total_days = total_days
        self.present_days = present_days

    def save(self):
        connection = sqlite3.connect("student_database.db")
        cursor = connection.cursor()

        cursor.execute("""
        INSERT INTO attendance
        (roll_no, total_days, present_days)
        VALUES (?, ?, ?)
        """, (
            self.roll_no,
            self.total_days,
            self.present_days
        ))

        connection.commit()
        connection.close()

        print("Attendance saved to database")

roll_no = int(input("Enter roll number: "))
total_days = int(input("Enter total days: "))
present_days = int(input("Enter present days: "))

attendance = Attendance(
    roll_no,
    total_days,
    present_days
)
attendance.save()

attendance_percentage = (present_days / total_days) * 100

print("Attendance Percentage:", attendance_percentage)

if attendance_percentage >= 75:
    print("Attendance Status: Eligible")
else:
    print("Attendance Status: Not Eligible")