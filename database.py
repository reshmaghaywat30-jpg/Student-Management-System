import sqlite3


# =========================================================
# DATABASE CONNECTION
# =========================================================

def get_connection():
    return sqlite3.connect("student_database.db")


# =========================================================
# CREATE TABLES
# =========================================================

def create_tables():

    connection = get_connection()
    cursor = connection.cursor()

    # =====================================================
    # STUDENTS TABLE
    # =====================================================

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            roll_no INTEGER UNIQUE NOT NULL,
            name TEXT NOT NULL,
            department TEXT,
            semester INTEGER,
            contact TEXT
        )
    """)

    # =====================================================
    # MARKS TABLE
    # =====================================================

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS marks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            roll_no INTEGER,
            python INTEGER,
            java INTEGER,
            dbms INTEGER,
            maths INTEGER,
            computer INTEGER
        )
    """)

    # =====================================================
    # ATTENDANCE TABLE
    # =====================================================

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            roll_no INTEGER,
            total_days INTEGER,
            present_days INTEGER,
            percentage REAL
        )
    """)

    # =====================================================
    # FIX OLD ATTENDANCE TABLE
    # =====================================================

    cursor.execute("PRAGMA table_info(attendance)")

    attendance_columns = [
        row[1] for row in cursor.fetchall()
    ]

    # If old database does not have percentage column
    if "percentage" not in attendance_columns:

        cursor.execute("""
            ALTER TABLE attendance
            ADD COLUMN percentage REAL
        """)

        # Calculate percentage for old records
        cursor.execute("""
            UPDATE attendance
            SET percentage =
                CASE
                    WHEN total_days > 0
                    THEN (CAST(present_days AS REAL) / total_days) * 100
                    ELSE 0
                END
        """)

    connection.commit()
    connection.close()


# =========================================================
# STUDENT MANAGEMENT
# =========================================================

def add_student(roll_no, name, department, semester, contact):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO students
        (roll_no, name, department, semester, contact)
        VALUES (?, ?, ?, ?, ?)
    """, (
        roll_no,
        name,
        department,
        semester,
        contact
    ))

    connection.commit()
    connection.close()


def update_student(
    roll_no,
    name,
    department,
    semester,
    contact
):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE students
        SET name = ?,
            department = ?,
            semester = ?,
            contact = ?
        WHERE roll_no = ?
    """, (
        name,
        department,
        semester,
        contact,
        roll_no
    ))

    rows = cursor.rowcount

    connection.commit()
    connection.close()

    return rows


def delete_student(roll_no):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM students
        WHERE roll_no = ?
    """, (roll_no,))

    rows = cursor.rowcount

    connection.commit()
    connection.close()

    return rows


def search_student(roll_no):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM students
        WHERE roll_no = ?
    """, (roll_no,))

    student = cursor.fetchone()

    connection.close()

    return student


def get_all_students():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM students
        ORDER BY roll_no
    """)

    students = cursor.fetchall()

    connection.close()

    return students


# =========================================================
# MARKS MANAGEMENT
# =========================================================

def add_marks(
    roll_no,
    python,
    java,
    dbms,
    maths,
    computer
):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO marks
        (roll_no, python, java, dbms, maths, computer)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        roll_no,
        python,
        java,
        dbms,
        maths,
        computer
    ))

    connection.commit()
    connection.close()


def update_marks(
    roll_no,
    python,
    java,
    dbms,
    maths,
    computer
):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE marks
        SET python = ?,
            java = ?,
            dbms = ?,
            maths = ?,
            computer = ?
        WHERE roll_no = ?
    """, (
        python,
        java,
        dbms,
        maths,
        computer,
        roll_no
    ))

    rows = cursor.rowcount

    connection.commit()
    connection.close()

    return rows


def delete_marks(roll_no):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM marks
        WHERE roll_no = ?
    """, (roll_no,))

    rows = cursor.rowcount

    connection.commit()
    connection.close()

    return rows


def search_marks(roll_no):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM marks
        WHERE roll_no = ?
        ORDER BY id DESC
        LIMIT 1
    """, (roll_no,))

    marks = cursor.fetchone()

    connection.close()

    return marks


def get_all_marks():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM marks
        ORDER BY roll_no
    """)

    marks = cursor.fetchall()

    connection.close()

    return marks


# =========================================================
# ATTENDANCE MANAGEMENT
# =========================================================

def add_attendance(
    roll_no,
    total_days,
    present_days
):

    if total_days <= 0:
        raise ValueError(
            "Total days must be greater than 0"
        )

    if present_days < 0 or present_days > total_days:
        raise ValueError(
            "Present days must be between 0 and total days"
        )

    percentage = (
        present_days / total_days
    ) * 100

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO attendance
        (
            roll_no,
            total_days,
            present_days,
            percentage
        )
        VALUES (?, ?, ?, ?)
    """, (
        roll_no,
        total_days,
        present_days,
        percentage
    ))

    connection.commit()
    connection.close()

    return percentage


# =========================================================
# SEARCH ATTENDANCE
# =========================================================

def search_attendance(roll_no):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM attendance
        WHERE roll_no = ?
        ORDER BY id DESC
        LIMIT 1
    """, (roll_no,))

    attendance = cursor.fetchone()

    connection.close()

    return attendance


# =========================================================
# GET ALL ATTENDANCE
# =========================================================

def get_all_attendance():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM attendance
        ORDER BY roll_no
    """)

    attendance = cursor.fetchall()

    connection.close()

    return attendance


# =========================================================
# UPDATE ATTENDANCE
# =========================================================

def update_attendance(
    roll_no,
    total_days,
    present_days
):

    if total_days <= 0:
        raise ValueError(
            "Total days must be greater than 0"
        )

    if present_days < 0 or present_days > total_days:
        raise ValueError(
            "Present days must be between 0 and total days"
        )

    percentage = (
        present_days / total_days
    ) * 100

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE attendance
        SET total_days = ?,
            present_days = ?,
            percentage = ?
        WHERE roll_no = ?
    """, (
        total_days,
        present_days,
        percentage,
        roll_no
    ))

    rows = cursor.rowcount

    connection.commit()
    connection.close()

    return rows


# =========================================================
# DELETE ATTENDANCE
# =========================================================

def delete_attendance(roll_no):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM attendance
        WHERE roll_no = ?
    """, (roll_no,))

    rows = cursor.rowcount

    connection.commit()
    connection.close()

    return rows


# =========================================================
# CREATE TABLES AUTOMATICALLY
# =========================================================

create_tables()
def fix_attendance_table():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("PRAGMA table_info(attendance)")

    columns = [row[1] for row in cursor.fetchall()]

    if "percentage" not in columns:

        cursor.execute("""
            ALTER TABLE attendance
            ADD COLUMN percentage REAL
        """)

        cursor.execute("""
            UPDATE attendance
            SET percentage =
                CASE
                    WHEN total_days > 0
                    THEN (CAST(present_days AS REAL) / total_days) * 100
                    ELSE 0
                END
        """)

    connection.commit()
    connection.close()


create_tables()
fix_attendance_table()