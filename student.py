import sqlite3

class Student:

    def __init__(self, name, roll_no, department, semester, contact):
        self.name = name
        self.roll_no = roll_no
        self.department = department
        self.semester = semester
        self.contact = contact

    def save(self):
        connection = sqlite3.connect("student_database.db")
        cursor = connection.cursor()

        cursor.execute("""
        INSERT INTO students
        (roll_no, name, department, semester, contact)
        VALUES (?, ?, ?, ?, ?)
        """, (
            self.roll_no,
            self.name,
            self.department,
            self.semester,
            self.contact
        ))

        connection.commit()
        connection.close()

        print("Student saved to database")

#student1 = Student(
#    "Reshma",
#    7,
#   "Computer",
#   5,
#   "7498631150"
#)


##print(student1.name)
#print(student1.roll_no)
#print(student1.department)
#print(student1.semester)
#print(student1.contact)

#student2 = Student(
#    "Amit",
#    103,
#    "Computer",
#    4,
#    "9123456789"
#)

#student2.save()

name = input("Enter student name: ")
roll_no = int(input("Enter roll number: "))
department = input("Enter department: ")
semester = int(input("Enter semester: "))
contact = input("Enter contact: ")

student = Student(
    name,
    roll_no,
    department,
    semester,
    contact
)

student.save()