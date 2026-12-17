import sqlite3


class Marks:

    def __init__(self, roll_no, python, java, dbms, maths, computer):
        self.roll_no = roll_no
        self.python = python
        self.java = java
        self.dbms = dbms
        self.maths = maths
        self.computer = computer

    def save(self):
        connection = sqlite3.connect("student_database.db")
        cursor = connection.cursor()

        cursor.execute("""
        INSERT INTO marks
        (roll_no, python, java, dbms, maths, computer)
        VALUES (?, ?, ?, ?, ?, ?)
        """, (
            self.roll_no,
            self.python,
            self.java,
            self.dbms,
            self.maths,
            self.computer
        ))

        connection.commit()
        connection.close()

        print("Marks saved to database")


roll_no = int(input("Enter roll number: "))

python = int(input("Enter Python marks: "))
java = int(input("Enter Java marks: "))
dbms = int(input("Enter DBMS marks: "))
maths = int(input("Enter Maths marks: "))
computer = int(input("Enter Computer marks: "))


marks = Marks(
    roll_no,
    python,
    java,
    dbms,
    maths,
    computer
)

marks.save()