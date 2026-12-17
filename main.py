import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import sqlite3
import hashlib

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from prediction import open_prediction
from database import (
    add_student,
    update_student,
    delete_student,
    search_student,
    get_all_students,
    add_marks,
    update_marks,
    delete_marks,
    search_marks,
    get_all_marks,
    add_attendance,
    search_attendance,
    get_all_attendance,
    update_attendance,
    delete_attendance
)
# =========================================================
# MAIN WINDOW
# =========================================================
root = tk.Tk()
root.title("Student Management System")
root.geometry("1200x750")
root.resizable(True, True)
# =========================================================
# BACKGROUND FUNCTION
# =========================================================
def set_background(window, width, height):
    bg_original = Image.open("dashboard_bg.jpg")

    def resize_background(event=None):
        w = max(window.winfo_width(), width)
        h = max(window.winfo_height(), height)

        bg = bg_original.resize((w, h))
        photo = ImageTk.PhotoImage(bg)

        background.configure(image=photo)
        background.image = photo

    background = tk.Label(
        window,
        bd=0
    )

    background.place(
        x=0,
        y=0,
        relwidth=1,
        relheight=1
    )

    background.lower()
    window.bind("<Configure>", resize_background)
    resize_background() 

# =========================================================
# LANDING PAGE + LOGIN + REGISTRATION
# =========================================================

def get_db_connection():
    return sqlite3.connect("student_database.db")


def create_users_table():
    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)

    # Existing project login remains available.
    admin_password = hashlib.sha256("1234".encode()).hexdigest()

    cursor.execute(
        "SELECT id FROM users WHERE username = ?",
        ("admin",)
    )

    if cursor.fetchone() is None:
        cursor.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            ("admin", admin_password)
        )

    connection.commit()
    connection.close()


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def clear_root():
    for widget in root.winfo_children():
        widget.destroy()


def resize_image_background(window, image_path, width, height):
    try:
        bg_original = Image.open(image_path)

        def resize_background(event=None):
            w = max(window.winfo_width(), width)
            h = max(window.winfo_height(), height)

            bg = bg_original.resize((w, h))
            photo = ImageTk.PhotoImage(bg)

            background.configure(image=photo)
            background.image = photo

        background = tk.Label(window, bd=0)
        background.place(x=0, y=0, relwidth=1, relheight=1)
        background.lower()

        window.bind("<Configure>", resize_background)
        resize_background()

        return background

    except Exception:
        window.configure(bg="#DCE6F1")
        return None


def set_background(window, width, height):
    bg_original = Image.open("dashboard_bg.jpg")

    def resize_background(event=None):
        w = max(window.winfo_width(), width)
        h = max(window.winfo_height(), height)

        bg = bg_original.resize((w, h))
        photo = ImageTk.PhotoImage(bg)

        background.configure(image=photo)
        background.image = photo

    background = tk.Label(window, bd=0)
    background.place(x=0, y=0, relwidth=1, relheight=1)
    background.lower()

    window.bind("<Configure>", resize_background)
    resize_background()


def show_landing_page():

    clear_root()

    root.title("Student Management System")
    root.geometry("1200x750")
    root.resizable(True, True)

    # Full landing-page image
    try:
        landing_original = Image.open("landing1_bg_jpg.png")

        def resize_landing(event=None):
            w = max(root.winfo_width(), 1200)
            h = max(root.winfo_height(), 750)

            landing = landing_original.resize((w, h))
            photo = ImageTk.PhotoImage(landing)

            landing_label.configure(image=photo)
            landing_label.image = photo

        landing_label = tk.Label(root, bd=0)
        landing_label.place(x=0, y=0, relwidth=1, relheight=1)
        landing_label.lower()

        root.bind("<Configure>", resize_landing)
        resize_landing()

    except Exception as e:
        root.configure(bg="#EAF3FF")
        messagebox.showwarning(
            "Landing Page",
            "landing1_bg_jpg.png not found. Please keep it in the same folder as main.py."
        )

    # Real clickable GET STARTED button.
    # It is placed over the button area of the background image.
    get_started_button = tk.Button(
        root,
        text="GET STARTED  →",
        command=show_login_page,
        font=("Segoe UI", 16, "bold"),
        width=24,
        bg="#16458A",
        fg="white",
        activebackground="#123A73",
        activeforeground="white",
        bd=0,
        relief="flat",
        cursor="hand2",
        padx=10,
        pady=10
    )

    get_started_button.place(
        relx=0.50,
        rely=0.775,
        anchor="center"
    )

    # Keep button above the background.
    get_started_button.lift()

def show_login_page():

    clear_root()

    root.title("Student Management System - Login")
    root.geometry("1200x750")
    root.resizable(True, True)

    set_background(root, 1200, 750)

    tk.Label(
        root,
        text="STUDENT MANAGEMENT SYSTEM",
        font=("Segoe UI", 25, "bold"),
        fg="white",
        bg="#1F4E79",
        padx=15,
        pady=8
    ).pack(pady=(20, 10))

    try:
        login_image = Image.open("login_bg.jpg")
        login_image = login_image.resize((300, 190))
        login_photo = ImageTk.PhotoImage(login_image)

        login_image_label = tk.Label(
            root,
            image=login_photo,
            bd=0
        )
        login_image_label.pack(pady=5)
        login_image_label.image = login_photo
    except Exception:
        pass

    login_frame = tk.Frame(
        root,
        bg="white",
        padx=20,
        pady=10
    )
    login_frame.pack(pady=5)

    tk.Label(
        login_frame,
        text="Username:",
        font=("Segoe UI", 11, "bold"),
        bg="white"
    ).grid(row=0, column=0, padx=10, pady=6)

    username_entry = tk.Entry(
        login_frame,
        width=25,
        font=("Segoe UI", 12)
    )
    username_entry.grid(row=0, column=1, padx=10, pady=6)

    tk.Label(
        login_frame,
        text="Password:",
        font=("Segoe UI", 11, "bold"),
        bg="white"
    ).grid(row=1, column=0, padx=10, pady=6)

    password_entry = tk.Entry(
        login_frame,
        width=25,
        font=("Segoe UI", 12),
        show="*"
    )
    password_entry.grid(row=1, column=1, padx=10, pady=6)

    def login():

        username = username_entry.get().strip()
        password = password_entry.get()

        if not username or not password:
            messagebox.showwarning(
                "Login",
                "Please enter Username and Password"
            )
            return

        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.execute(
            "SELECT password FROM users WHERE username = ?",
            (username,)
        )

        result = cursor.fetchone()
        connection.close()

        if result and result[0] == hash_password(password):
            open_dashboard()
        else:
            messagebox.showerror(
                "Login",
                "Invalid Username or Password"
            )

    tk.Button(
        root,
        text="LOGIN",
        command=login,
        width=15,
        font=("Segoe UI", 12, "bold"),
        bg="#1F4E79",
        fg="white",
        activebackground="#2874A6",
        activeforeground="white",
        bd=0,
        padx=10,
        pady=8,
        cursor="hand2"
    ).pack(pady=10)

    tk.Label(
        root,
        text="Don't have an account?",
        font=("Segoe UI", 10),
        fg="white",
        bg="#333333",
        padx=8,
        pady=3
    ).pack(pady=(2, 4))

    tk.Button(
        root,
        text="REGISTER",
        command=show_registration_page,
        width=15,
        font=("Segoe UI", 11, "bold"),
        bg="#148F77",
        fg="white",
        activebackground="#117A65",
        activeforeground="white",
        bd=0,
        padx=10,
        pady=7,
        cursor="hand2"
    ).pack()


def show_registration_page():

    clear_root()

    root.title("Student Management System - Registration")
    root.geometry("1200x750")
    root.resizable(True, True)

    set_background(root, 1200, 750)

    tk.Label(
        root,
        text="CREATE ACCOUNT",
        font=("Segoe UI", 25, "bold"),
        fg="white",
        bg="#148F77",
        padx=20,
        pady=8
    ).pack(pady=(55, 25))

    register_frame = tk.Frame(
        root,
        bg="white",
        padx=35,
        pady=25
    )
    register_frame.pack()

    tk.Label(
        register_frame,
        text="Username:",
        font=("Segoe UI", 11, "bold"),
        bg="white"
    ).grid(row=0, column=0, padx=10, pady=8)

    register_username = tk.Entry(
        register_frame,
        width=25,
        font=("Segoe UI", 12)
    )
    register_username.grid(row=0, column=1, padx=10, pady=8)

    tk.Label(
        register_frame,
        text="Password:",
        font=("Segoe UI", 11, "bold"),
        bg="white"
    ).grid(row=1, column=0, padx=10, pady=8)

    register_password = tk.Entry(
        register_frame,
        width=25,
        font=("Segoe UI", 12),
        show="*"
    )
    register_password.grid(row=1, column=1, padx=10, pady=8)

    tk.Label(
        register_frame,
        text="Confirm Password:",
        font=("Segoe UI", 11, "bold"),
        bg="white"
    ).grid(row=2, column=0, padx=10, pady=8)

    confirm_password = tk.Entry(
        register_frame,
        width=25,
        font=("Segoe UI", 12),
        show="*"
    )
    confirm_password.grid(row=2, column=1, padx=10, pady=8)

    def register_user():

        username = register_username.get().strip()
        password = register_password.get()
        confirm = confirm_password.get()

        if not username or not password or not confirm:
            messagebox.showwarning(
                "Registration",
                "Please fill all fields"
            )
            return

        if len(username) < 3:
            messagebox.showwarning(
                "Registration",
                "Username must contain at least 3 characters"
            )
            return

        if len(password) < 4:
            messagebox.showwarning(
                "Registration",
                "Password must contain at least 4 characters"
            )
            return

        if password != confirm:
            messagebox.showerror(
                "Registration",
                "Password and Confirm Password do not match"
            )
            return

        connection = get_db_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                "INSERT INTO users (username, password) VALUES (?, ?)",
                (username, hash_password(password))
            )
            connection.commit()
            connection.close()

            messagebox.showinfo(
                "Registration",
                "Registration successful!\nPlease login."
            )

            show_login_page()

        except sqlite3.IntegrityError:
            connection.close()
            messagebox.showerror(
                "Registration",
                "Username already exists. Please choose another username."
            )

        except Exception as e:
            connection.close()
            messagebox.showerror(
                "Registration",
                str(e)
            )

    tk.Button(
        register_frame,
        text="REGISTER",
        command=register_user,
        width=18,
        font=("Segoe UI", 11, "bold"),
        bg="#148F77",
        fg="white",
        activebackground="#117A65",
        activeforeground="white",
        bd=0,
        pady=8,
        cursor="hand2"
    ).grid(
        row=3,
        column=0,
        columnspan=2,
        pady=(15, 8)
    )

    tk.Button(
        register_frame,
        text="BACK TO LOGIN",
        command=show_login_page,
        width=18,
        font=("Segoe UI", 10, "bold"),
        bg="#566573",
        fg="white",
        bd=0,
        pady=7,
        cursor="hand2"
    ).grid(
        row=4,
        column=0,
        columnspan=2,
        pady=5
    )
# Create the users table without changing the existing student/marks/attendance tables.
create_users_table()
# =========================================================
# STUDENT MANAGEMENT
# =========================================================

def open_student_management():

    window = tk.Toplevel(root)

    window.title("Student Management")
    window.geometry("1200x750")
    window.resizable(True, True)

    set_background(window, 1200, 750)

    tk.Label(
        window,
        text="STUDENT MANAGEMENT",
        font=("Segoe UI", 25, "bold"),
        fg="white",
        bg="#1F4E79",
        padx=20,
        pady=8
    ).pack(pady=(20, 10))


    # =====================================================
    # FORM
    # =====================================================

    form = tk.Frame(
        window,
        bg="white",
        padx=25,
        pady=15
    )

    form.pack()


    # Entries

    labels = [
        "Roll No:",
        "Name:",
        "Department:",
        "Semester:",
        "Contact:"
    ]

    entries = []

    for i, text in enumerate(labels):

        tk.Label(
            form,
            text=text,
            font=("Segoe UI", 11, "bold"),
            bg="white"
        ).grid(
            row=i,
            column=0,
            padx=10,
            pady=5
        )

        entry = tk.Entry(
            form,
            width=30,
            font=("Segoe UI", 11)
        )

        entry.grid(
            row=i,
            column=1,
            padx=10,
            pady=5
        )

        entries.append(entry)


    roll_entry = entries[0]
    name_entry = entries[1]
    department_entry = entries[2]
    semester_entry = entries[3]
    contact_entry = entries[4]


    # =====================================================
    # LIST
    # =====================================================

    student_list = tk.Listbox(
        window,
        width=110,
        height=8,
        font=("Consolas", 10)
    )

    student_list.pack(
        padx=30,
        pady=10
    )


    def refresh_list():

        student_list.delete(
            0,
            tk.END
        )

        student_list.insert(
            tk.END,
            "Roll No    Name           Department      Semester    Contact"
        )

        student_list.insert(
            tk.END,
            "-" * 85
        )

        students = get_all_students()

        for student in students:

            _, roll, name, dept, sem, contact = student

            student_list.insert(
                tk.END,
                f"{roll:<10}{name:<15}{dept:<16}{sem:<12}{contact}"
            )


    # =====================================================
    # CLEAR
    # =====================================================

    def clear_fields():

        for entry in entries:

            entry.delete(
                0,
                tk.END
            )


    # =====================================================
    # ADD
    # =====================================================

    def save_student():

        try:

            roll = int(roll_entry.get())
            name = name_entry.get().strip()
            dept = department_entry.get().strip()
            sem = int(semester_entry.get())
            contact = contact_entry.get().strip()

            if not name or not dept or not contact:

                messagebox.showerror(
                    "Error",
                    "Please fill all fields"
                )

                return

            add_student(
                roll,
                name,
                dept,
                sem,
                contact
            )

            messagebox.showinfo(
                "Success",
                "Student added successfully!"
            )

            clear_fields()
            refresh_list()

        except ValueError:

            messagebox.showerror(
                "Error",
                "Roll No and Semester must be numbers"
            )

        except Exception as e:

            messagebox.showerror(
                "Database Error",
                str(e)
            )


    # =====================================================
    # UPDATE
    # =====================================================

    def update():

        try:

            roll = int(roll_entry.get())
            name = name_entry.get().strip()
            dept = department_entry.get().strip()
            sem = int(semester_entry.get())
            contact = contact_entry.get().strip()

            result = update_student(
                roll,
                name,
                dept,
                sem,
                contact
            )

            if result:

                messagebox.showinfo(
                    "Success",
                    "Student updated successfully!"
                )

                refresh_list()

            else:

                messagebox.showwarning(
                    "Not Found",
                    "Student not found"
                )

        except ValueError:

            messagebox.showerror(
                "Error",
                "Please enter valid values"
            )


    # =====================================================
    # DELETE
    # =====================================================

    def delete():

        try:

            roll = int(
                roll_entry.get()
            )

            result = delete_student(roll)

            if result:

                messagebox.showinfo(
                    "Success",
                    "Student deleted successfully!"
                )

                clear_fields()
                refresh_list()

            else:

                messagebox.showwarning(
                    "Not Found",
                    "Student not found"
                )

        except ValueError:

            messagebox.showerror(
                "Error",
                "Enter valid Roll No"
            )


    # =====================================================
    # SEARCH
    # =====================================================

    def search():

        try:

            roll = int(
                roll_entry.get()
            )

            student = search_student(roll)

            if student:

                _, roll, name, dept, sem, contact = student

                name_entry.delete(0, tk.END)
                name_entry.insert(0, name)

                department_entry.delete(0, tk.END)
                department_entry.insert(0, dept)

                semester_entry.delete(0, tk.END)
                semester_entry.insert(0, sem)

                contact_entry.delete(0, tk.END)
                contact_entry.insert(0, contact)

                messagebox.showinfo(
                    "Found",
                    "Student found!"
                )

            else:

                messagebox.showwarning(
                    "Not Found",
                    "Student not found"
                )

        except ValueError:

            messagebox.showerror(
                "Error",
                "Enter valid Roll No"
            )


    # =====================================================
    # BUTTONS
    # =====================================================

    button_frame = tk.Frame(
        window,
        bg="white"
    )

    button_frame.pack(pady=5)


    tk.Button(
        button_frame,
        text="ADD STUDENT",
        command=save_student,
        width=15,
        bg="#1F4E79",
        fg="white",
        font=("Segoe UI", 10, "bold")
    ).grid(row=0, column=0, padx=5)


    tk.Button(
        button_frame,
        text="UPDATE",
        command=update,
        width=15,
        bg="#2874A6",
        fg="white",
        font=("Segoe UI", 10, "bold")
    ).grid(row=0, column=1, padx=5)


    tk.Button(
        button_frame,
        text="DELETE",
        command=delete,
        width=15,
        bg="#C0392B",
        fg="white",
        font=("Segoe UI", 10, "bold")
    ).grid(row=0, column=2, padx=5)


    tk.Button(
        button_frame,
        text="SEARCH",
        command=search,
        width=15,
        bg="#148F77",
        fg="white",
        font=("Segoe UI", 10, "bold")
    ).grid(row=0, column=3, padx=5)


    refresh_list()
#=========================================================
# MARKS MANAGEMENT
# =========================================================
def open_marks():

    window = tk.Toplevel(root)

    window.title("Marks Management")
    window.geometry("1200x750")
    window.resizable(True, True)

    set_background(window, 1200, 750)

    tk.Label(
        window,
        text="MARKS MANAGEMENT",
        font=("Segoe UI", 25, "bold"),
        fg="white",
        bg="#1F4E79",
        padx=20,
        pady=8
    ).pack(pady=(20, 10))


    # =====================================================
    # FORM
    # =====================================================

    form = tk.Frame(
        window,
        bg="white",
        padx=30,
        pady=15
    )

    form.pack()


    subjects = [
        "Roll No",
        "Python",
        "Java",
        "DBMS",
        "Maths",
        "Computer"
    ]

    entries = []

    for i, subject in enumerate(subjects):

        tk.Label(
            form,
            text=subject + ":",
            font=("Segoe UI", 11, "bold"),
            bg="white"
        ).grid(
            row=i,
            column=0,
            padx=10,
            pady=4
        )

        entry = tk.Entry(
            form,
            width=25,
            font=("Segoe UI", 11)
        )

        entry.grid(
            row=i,
            column=1,
            padx=10,
            pady=4
        )

        entries.append(entry)


    roll_entry = entries[0]
    python_entry = entries[1]
    java_entry = entries[2]
    dbms_entry = entries[3]
    maths_entry = entries[4]
    computer_entry = entries[5]


    # =====================================================
    # CLEAR FIELDS
    # =====================================================

    def clear_fields():

        for entry in entries:
            entry.delete(0, tk.END)


    # =====================================================
    # CALCULATE RESULT
    # =====================================================

    def calculate_result(marks):

        total = sum(marks)

        percentage = total / 5


        if percentage >= 90:
            grade = "A+"

        elif percentage >= 80:
            grade = "A"

        elif percentage >= 70:
            grade = "B"

        elif percentage >= 60:
            grade = "C"

        elif percentage >= 50:
            grade = "D"

        else:
            grade = "F"


        result = "PASS" if all(
            mark >= 35 for mark in marks
        ) else "FAIL"


        return total, percentage, grade, result


    # =====================================================
    # SAVE MARKS
    # =====================================================

    def save_marks():

        try:

            roll = int(roll_entry.get())

            marks = [
                int(python_entry.get()),
                int(java_entry.get()),
                int(dbms_entry.get()),
                int(maths_entry.get()),
                int(computer_entry.get())
            ]


            # Validate marks

            if any(
                mark < 0 or mark > 100
                for mark in marks
            ):

                messagebox.showerror(
                    "Error",
                    "Marks must be between 0 and 100"
                )

                return


            # Save in database

            add_marks(
                roll,
                *marks
            )


            # Calculate result

            total, percentage, grade, result = (
                calculate_result(marks)
            )


            messagebox.showinfo(
                "Result",
                f"Roll No: {roll}\n\n"
                f"Total Marks: {total}/500\n"
                f"Percentage: {percentage:.2f}%\n"
                f"Grade: {grade}\n"
                f"Result: {result}"
            )


        except ValueError:

            messagebox.showerror(
                "Error",
                "Please enter numbers only"
            )

        except Exception as e:

            messagebox.showerror(
                "Database Error",
                str(e)
            )


    # =====================================================
    # SEARCH MARKS
    # =====================================================

    def search():

        try:

            roll = int(
                roll_entry.get()
            )


            marks = search_marks(roll)


            if marks:

                # marks structure:
                # ID, Roll No, Python, Java, DBMS, Maths, Computer

                python_entry.delete(0, tk.END)
                python_entry.insert(0, marks[2])

                java_entry.delete(0, tk.END)
                java_entry.insert(0, marks[3])

                dbms_entry.delete(0, tk.END)
                dbms_entry.insert(0, marks[4])

                maths_entry.delete(0, tk.END)
                maths_entry.insert(0, marks[5])

                computer_entry.delete(0, tk.END)
                computer_entry.insert(0, marks[6])


                messagebox.showinfo(
                    "Found",
                    "Marks found successfully!"
                )


            else:

                messagebox.showwarning(
                    "Not Found",
                    "Marks not found for this Roll No"
                )


        except ValueError:

            messagebox.showerror(
                "Error",
                "Enter valid Roll No"
            )


    # =====================================================
    # UPDATE MARKS
    # =====================================================

    def update():

        try:

            roll = int(
                roll_entry.get()
            )

            marks = [
                int(python_entry.get()),
                int(java_entry.get()),
                int(dbms_entry.get()),
                int(maths_entry.get()),
                int(computer_entry.get())
            ]


            if any(
                mark < 0 or mark > 100
                for mark in marks
            ):

                messagebox.showerror(
                    "Error",
                    "Marks must be between 0 and 100"
                )

                return


            result = update_marks(
                roll,
                *marks
            )


            if result:

                messagebox.showinfo(
                    "Success",
                    "Marks updated successfully!"
                )

            else:

                messagebox.showwarning(
                    "Not Found",
                    "Marks not found"
                )


        except ValueError:

            messagebox.showerror(
                "Error",
                "Please enter valid values"
            )


    # =====================================================
    # DELETE MARKS
    # =====================================================

    def delete():

        try:

            roll = int(
                roll_entry.get()
            )


            result = delete_marks(
                roll
            )


            if result:

                messagebox.showinfo(
                    "Success",
                    "Marks deleted successfully!"
                )

                clear_fields()


            else:

                messagebox.showwarning(
                    "Not Found",
                    "Marks not found"
                )


        except ValueError:

            messagebox.showerror(
                "Error",
                "Enter valid Roll No"
            )


    # =====================================================
    # VIEW RESULT
    # =====================================================

    def view_result():

        try:

            roll = int(
                roll_entry.get()
            )


            marks_data = search_marks(
                roll
            )


            if not marks_data:

                messagebox.showwarning(
                    "Not Found",
                    "Marks not found for this Roll No"
                )

                return


            marks = [
                marks_data[2],
                marks_data[3],
                marks_data[4],
                marks_data[5],
                marks_data[6]
            ]


            total, percentage, grade, result = (
                calculate_result(marks)
            )


            result_window = tk.Toplevel(
                window
            )

            result_window.title(
                "Student Result"
            )

            result_window.geometry(
                "500x500"
            )

            result_window.resizable(
                False,
                False
            )


            tk.Label(
                result_window,
                text="STUDENT RESULT",
                font=("Segoe UI", 22, "bold"),
                fg="white",
                bg="#1F4E79",
                padx=20,
                pady=10
            ).pack(
                fill="x"
            )


            result_frame = tk.Frame(
                result_window,
                bg="white",
                padx=30,
                pady=20
            )

            result_frame.pack(
                pady=20
            )


            result_text = (
                f"Roll No       : {roll}\n\n"
                f"Python        : {marks[0]}\n"
                f"Java          : {marks[1]}\n"
                f"DBMS          : {marks[2]}\n"
                f"Maths         : {marks[3]}\n"
                f"Computer      : {marks[4]}\n"
                f"\n"
                f"Total         : {total}/500\n"
                f"Percentage    : {percentage:.2f}%\n"
                f"Grade         : {grade}\n"
                f"Result        : {result}"
            )


            tk.Label(
                result_frame,
                text=result_text,
                font=("Consolas", 13, "bold"),
                bg="white",
                justify="left"
            ).pack()


        except ValueError:

            messagebox.showerror(
                "Error",
                "Enter valid Roll No"
            )


    # =====================================================
    # BUTTON FRAME
    # =====================================================

    button_frame = tk.Frame(
        window,
        bg="white"
    )

    button_frame.pack(
        pady=10
    )


    # =====================================================
    # BUTTON 1 - SAVE
    # =====================================================

    tk.Button(
        button_frame,
        text="SAVE & CALCULATE",
        command=save_marks,
        width=18,
        bg="#1F4E79",
        fg="white",
        font=("Segoe UI", 10, "bold"),
        cursor="hand2"
    ).grid(
        row=0,
        column=0,
        padx=5,
        pady=5
    )


    # =====================================================
    # BUTTON 2 - SEARCH
    # =====================================================

    tk.Button(
        button_frame,
        text="SEARCH",
        command=search,
        width=15,
        bg="#148F77",
        fg="white",
        font=("Segoe UI", 10, "bold"),
        cursor="hand2"
    ).grid(
        row=0,
        column=1,
        padx=5,
        pady=5
    )


    # =====================================================
    # BUTTON 3 - UPDATE
    # =====================================================

    tk.Button(
        button_frame,
        text="UPDATE",
        command=update,
        width=15,
        bg="#2874A6",
        fg="white",
        font=("Segoe UI", 10, "bold"),
        cursor="hand2"
    ).grid(
        row=0,
        column=2,
        padx=5,
        pady=5
    )


    # =====================================================
    # BUTTON 4 - DELETE
    # =====================================================

    tk.Button(
        button_frame,
        text="DELETE",
        command=delete,
        width=15,
        bg="#C0392B",
        fg="white",
        font=("Segoe UI", 10, "bold"),
        cursor="hand2"
    ).grid(
        row=1,
        column=0,
        padx=5,
        pady=5
    )


    # =====================================================
    # BUTTON 5 - VIEW RESULT
    # =====================================================

    tk.Button(
        button_frame,
        text="VIEW RESULT",
        command=view_result,
        width=15,
        bg="#7D3C98",
        fg="white",
        font=("Segoe UI", 10, "bold"),
        cursor="hand2"
    ).grid(
        row=1,
        column=1,
        padx=5,
        pady=5
    )


    # =====================================================
    # BUTTON 6 - CLEAR
    # =====================================================

    tk.Button(
        button_frame,
        text="CLEAR",
        command=clear_fields,
        width=15,
        bg="#566573",
        fg="white",
        font=("Segoe UI", 10, "bold"),
        cursor="hand2"
    ).grid(
        row=1,
        column=2,
        padx=5,
        pady=5
    )
# =========================================================
# ATTENDANCE
# =========================================================

def open_attendance():

    window = tk.Toplevel(root)
    window.title("Attendance Management")
    window.geometry("1200x750")
    window.resizable(True, True)

    set_background(window, 1200, 750)

    tk.Label(
        window,
        text="ATTENDANCE MANAGEMENT",
        font=("Segoe UI", 25, "bold"),
        fg="white",
        bg="#148F77",
        padx=20,
        pady=8
    ).pack(pady=(30, 20))

    form = tk.Frame(
        window,
        bg="white",
        padx=30,
        pady=20
    )
    form.pack()

    labels = [
        "Roll No:",
        "Total Days:",
        "Present Days:"
    ]

    entries = []

    for i, text in enumerate(labels):

        tk.Label(
            form,
            text=text,
            font=("Segoe UI", 11, "bold"),
            bg="white"
        ).grid(
            row=i,
            column=0,
            padx=10,
            pady=8
        )

        entry = tk.Entry(
            form,
            width=25,
            font=("Segoe UI", 11)
        )
        entry.grid(
            row=i,
            column=1,
            padx=10,
            pady=8
        )

        entries.append(entry)

    roll_entry = entries[0]
    total_entry = entries[1]
    present_entry = entries[2]

    # =====================================================
    # CLEAR
    # =====================================================

    def clear_fields():

        for entry in entries:
            entry.delete(0, tk.END)

    # =====================================================
    # CALCULATE / ADD
    # =====================================================

    def calculate():

        try:

            roll = int(roll_entry.get())
            total = int(total_entry.get())
            present = int(present_entry.get())

            if total <= 0:
                messagebox.showerror(
                    "Error",
                    "Total days must be greater than 0"
                )
                return

            if present < 0 or present > total:
                messagebox.showerror(
                    "Error",
                    "Present days must be between 0 and total days"
                )
                return

            percentage = (present / total) * 100

            add_attendance(
                roll,
                total,
                present
            )

            messagebox.showinfo(
                "Attendance",
                f"Attendance: {percentage:.2f}%"
            )

        except ValueError:

            messagebox.showerror(
                "Error",
                "Please enter numbers only"
            )

        except Exception as e:

            messagebox.showerror(
                "Database Error",
                str(e)
            )

    # =====================================================
    # SEARCH
    # =====================================================

    def search():

        try:

            roll = int(roll_entry.get())
            attendance = search_attendance(roll)

            if attendance:

                total_entry.delete(0, tk.END)
                total_entry.insert(0, attendance[2])

                present_entry.delete(0, tk.END)
                present_entry.insert(0, attendance[3])

                percentage = attendance[4]

                if percentage is None and attendance[2] > 0:
                    percentage = (
                        attendance[3] / attendance[2]
                    ) * 100

                messagebox.showinfo(
                    "Found",
                    f"Attendance Found!\n\n"
                    f"Percentage: {percentage:.2f}%"
                )

            else:

                messagebox.showwarning(
                    "Not Found",
                    "Attendance not found for this Roll No"
                )

        except ValueError:

            messagebox.showerror(
                "Error",
                "Enter valid Roll No"
            )

        except Exception as e:

            messagebox.showerror(
                "Database Error",
                str(e)
            )

    # =====================================================
    # UPDATE
    # =====================================================

    def update():

        try:

            roll = int(roll_entry.get())
            total = int(total_entry.get())
            present = int(present_entry.get())

            if total <= 0:
                messagebox.showerror(
                    "Error",
                    "Total days must be greater than 0"
                )
                return

            if present < 0 or present > total:
                messagebox.showerror(
                    "Error",
                    "Present days must be between 0 and total days"
                )
                return

            result = update_attendance(
                roll,
                total,
                present
            )

            if result:

                percentage = (present / total) * 100

                messagebox.showinfo(
                    "Success",
                    f"Attendance updated successfully!\n\n"
                    f"Percentage: {percentage:.2f}%"
                )

            else:

                messagebox.showwarning(
                    "Not Found",
                    "Attendance not found for this Roll No"
                )

        except ValueError:

            messagebox.showerror(
                "Error",
                "Please enter valid values"
            )

        except Exception as e:

            messagebox.showerror(
                "Database Error",
                str(e)
            )

    # =====================================================
    # DELETE
    # =====================================================

    def delete():

        try:

            roll = int(roll_entry.get())
            result = delete_attendance(roll)

            if result:

                messagebox.showinfo(
                    "Success",
                    "Attendance deleted successfully!"
                )
                clear_fields()

            else:

                messagebox.showwarning(
                    "Not Found",
                    "Attendance not found for this Roll No"
                )

        except ValueError:

            messagebox.showerror(
                "Error",
                "Enter valid Roll No"
            )

        except Exception as e:

            messagebox.showerror(
                "Database Error",
                str(e)
            )

    # =====================================================
    # BUTTONS
    # =====================================================

    button_frame = tk.Frame(
        window,
        bg="white"
    )
    button_frame.pack(pady=10)

    tk.Button(
        button_frame,
        text="CALCULATE ATTENDANCE",
        command=calculate,
        width=22,
        bg="#148F77",
        fg="white",
        font=("Segoe UI", 10, "bold"),
        cursor="hand2"
    ).grid(row=0, column=0, padx=5, pady=5)

    tk.Button(
        button_frame,
        text="SEARCH",
        command=search,
        width=15,
        bg="#2874A6",
        fg="white",
        font=("Segoe UI", 10, "bold"),
        cursor="hand2"
    ).grid(row=0, column=1, padx=5, pady=5)

    tk.Button(
        button_frame,
        text="UPDATE",
        command=update,
        width=15,
        bg="#7D3C98",
        fg="white",
        font=("Segoe UI", 10, "bold"),
        cursor="hand2"
    ).grid(row=0, column=2, padx=5, pady=5)

    tk.Button(
        button_frame,
        text="DELETE",
        command=delete,
        width=15,
        bg="#C0392B",
        fg="white",
        font=("Segoe UI", 10, "bold"),
        cursor="hand2"
    ).grid(row=1, column=0, padx=5, pady=5)

    tk.Button(
        button_frame,
        text="CLEAR",
        command=clear_fields,
        width=15,
        bg="#566573",
        fg="white",
        font=("Segoe UI", 10, "bold"),
        cursor="hand2"
    ).grid(row=1, column=1, padx=5, pady=5)


# =========================================================
# REPORTS
# =========================================================

def open_reports():

    window = tk.Toplevel(root)

    window.title("Reports & Analysis")
    window.geometry("1000x750")
    window.resizable(True, True)

    set_background(window, 1200, 750)

    tk.Label(
        window,
        text="REPORTS & ANALYSIS",
        font=("Segoe UI", 25, "bold"),
        fg="white",
        bg="#7D3C98",
        padx=20,
        pady=8
    ).pack(pady=(25, 15))


    # =====================================================
    # GET DATA FROM DATABASE
    # =====================================================

    students = get_all_students()
    marks = get_all_marks()
    attendance = get_all_attendance()


    # =====================================================
    # FIX OLD ATTENDANCE DATA
    # =====================================================

    attendance_data = []

    for record in attendance:

        if len(record) == 4:

            percentage = (
                record[3] / record[2]
            ) * 100

            attendance_data.append(
                (
                    record[0],
                    record[1],
                    record[2],
                    record[3],
                    percentage
                )
            )

        else:

            attendance_data.append(record)

    attendance = attendance_data


    # =====================================================
    # PANDAS DATAFRAMES
    # =====================================================

    student_df = pd.DataFrame(
        students,
        columns=[
            "ID",
            "Roll No",
            "Name",
            "Department",
            "Semester",
            "Contact"
        ]
    )

    marks_df = pd.DataFrame(
        marks,
        columns=[
            "ID",
            "Roll No",
            "Python",
            "Java",
            "DBMS",
            "Maths",
            "Computer"
        ]
    )

    attendance_df = pd.DataFrame(
        attendance,
        columns=[
            "ID",
            "Roll No",
            "Total Days",
            "Present Days",
            "Percentage"
        ]
    )


    # =====================================================
    # TOTAL STUDENTS
    # =====================================================

    total_students = len(student_df)


    # =====================================================
    # AVERAGE MARKS
    # =====================================================

    if not marks_df.empty:

        subject_columns = [
            "Python",
            "Java",
            "DBMS",
            "Maths",
            "Computer"
        ]

        average_marks = (
            marks_df[subject_columns]
            .mean()
            .mean()
        )

    else:

        average_marks = 0


    # =====================================================
    # AVERAGE ATTENDANCE
    # =====================================================

    if not attendance_df.empty:

        average_attendance = (
            attendance_df["Percentage"].mean()
        )

    else:

        average_attendance = 0


    # =====================================================
    # NUMPY CALCULATION
    # =====================================================

    if not marks_df.empty:

        marks_array = marks_df[
            [
                "Python",
                "Java",
                "DBMS",
                "Maths",
                "Computer"
            ]
        ].to_numpy()

        highest_mark = np.max(
            marks_array
        )

    else:

        highest_mark = 0


    # =====================================================
    # REPORT FRAME
    # =====================================================

    report_frame = tk.Frame(
        window,
        bg="white",
        padx=30,
        pady=25
    )

    report_frame.pack(
        pady=20
    )


    # =====================================================
    # TOTAL STUDENTS
    # =====================================================

    tk.Label(
        report_frame,
        text=f"TOTAL STUDENTS\n{total_students}",
        font=("Segoe UI", 16, "bold"),
        fg="#1F4E79",
        bg="white",
        width=20,
        height=3
    ).grid(
        row=0,
        column=0,
        padx=10
    )


    # =====================================================
    # AVERAGE MARKS
    # =====================================================

    tk.Label(
        report_frame,
        text=f"AVERAGE MARKS\n{average_marks:.2f}",
        font=("Segoe UI", 16, "bold"),
        fg="#2874A6",
        bg="white",
        width=20,
        height=3
    ).grid(
        row=0,
        column=1,
        padx=10
    )


    # =====================================================
    # ATTENDANCE
    # =====================================================

    tk.Label(
        report_frame,
        text=f"AVERAGE ATTENDANCE\n{average_attendance:.2f}%",
        font=("Segoe UI", 16, "bold"),
        fg="#148F77",
        bg="white",
        width=20,
        height=3
    ).grid(
        row=0,
        column=2,
        padx=10
    )


    # =====================================================
    # HIGHEST MARK
    # =====================================================

    tk.Label(
        report_frame,
        text=f"HIGHEST MARK\n{highest_mark}",
        font=("Segoe UI", 16, "bold"),
        fg="#7D3C98",
        bg="white",
        width=20,
        height=3
    ).grid(
        row=1,
        column=1,
        padx=10,
        pady=20
    )


    # =====================================================
    # SUBJECT-WISE GRAPH
    # =====================================================

    def show_subject_graph():

        if marks_df.empty:

            messagebox.showwarning(
                "No Data",
                "No marks data available"
            )

            return

        subjects = [
            "Python",
            "Java",
            "DBMS",
            "Maths",
            "Computer"
        ]

        averages = []

        for subject in subjects:

            average = marks_df[subject].mean()

            averages.append(average)

        plt.figure(
            figsize=(7, 5)
        )

        plt.bar(
            subjects,
            averages
        )

        plt.title(
            "Subject-wise Average Marks"
        )

        plt.xlabel(
            "Subjects"
        )

        plt.ylabel(
            "Average Marks"
        )

        plt.ylim(
            0,
            100
        )

        plt.xticks(
            rotation=20
        )

        plt.tight_layout()

        plt.show()


    # =====================================================
    # STUDENT PERFORMANCE GRAPH
    # =====================================================

    def show_student_graph():

        if marks_df.empty:

            messagebox.showwarning(
                "No Data",
                "No marks data available"
            )

            return

        subjects = [
            "Python",
            "Java",
            "DBMS",
            "Maths",
            "Computer"
        ]

        student_averages = (
            marks_df[subjects].mean(axis=1)
        )

        roll_numbers = (
            marks_df["Roll No"].astype(str)
        )

        plt.figure(
            figsize=(7, 5)
        )

        plt.bar(
            roll_numbers,
            student_averages
        )

        plt.title(
            "Student Performance Analysis"
        )

        plt.xlabel(
            "Roll Number"
        )

        plt.ylabel(
            "Average Marks"
        )

        plt.ylim(
            0,
            100
        )

        plt.tight_layout()

        plt.show()


    # =====================================================
    # ATTENDANCE GRAPH
    # =====================================================

    def show_attendance_graph():

        if attendance_df.empty:

            messagebox.showwarning(
                "No Data",
                "No attendance data available"
            )

            return

        roll_numbers = (
            attendance_df["Roll No"].astype(str)
        )

        percentages = (
            attendance_df["Percentage"]
        )

        plt.figure(
            figsize=(7, 5)
        )

        plt.bar(
            roll_numbers,
            percentages
        )

        plt.title(
            "Student Attendance Analysis"
        )

        plt.xlabel(
            "Roll Number"
        )

        plt.ylabel(
            "Attendance Percentage"
        )

        plt.ylim(
            0,
            100
        )

        plt.tight_layout()

        plt.show()


    # =====================================================
    # LOW ATTENDANCE
    # =====================================================

    def show_low_attendance():

        if attendance_df.empty:

            messagebox.showwarning(
                "No Data",
                "No attendance data available"
            )

            return

        low_attendance = attendance_df[
            attendance_df["Percentage"] < 75
        ]

        if low_attendance.empty:

            messagebox.showinfo(
                "Attendance Status",
                "All students have attendance above 75%."
            )

            return

        data_window = tk.Toplevel(
            window
        )

        data_window.title(
            "Low Attendance Students"
        )

        data_window.geometry(
            "700x400"
        )

        tk.Label(
            data_window,
            text="LOW ATTENDANCE STUDENTS",
            font=("Segoe UI", 18, "bold"),
            fg="#C0392B"
        ).pack(
            pady=15
        )

        text = tk.Text(
            data_window,
            font=("Consolas", 11)
        )

        text.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        text.insert(
            tk.END,
            low_attendance.to_string(
                index=False
            )
        )


    # =====================================================
    # TOP PERFORMER
    # =====================================================

    def show_top_performer():

        if marks_df.empty:

            messagebox.showwarning(
                "No Data",
                "No marks data available"
            )

            return

        subjects = [
            "Python",
            "Java",
            "DBMS",
            "Maths",
            "Computer"
        ]

        averages = (
            marks_df[subjects].mean(axis=1)
        )

        top_index = averages.idxmax()

        top_student = marks_df.loc[
            top_index
        ]

        roll_no = top_student["Roll No"]

        average = averages.loc[
            top_index
        ]

        student_data = student_df[
            student_df["Roll No"] == roll_no
        ]

        if not student_data.empty:

            student_name = student_data.iloc[0]["Name"]

        else:

            student_name = "Unknown"

        messagebox.showinfo(
            "Top Performer",
            f"TOP PERFORMER\n\n"
            f"Roll No: {roll_no}\n"
            f"Name: {student_name}\n"
            f"Average Marks: {average:.2f}"
        )


    # =====================================================
    # SHOW COMPLETE DATA
    # =====================================================

    def show_data():

        data_window = tk.Toplevel(
            window
        )

        data_window.title(
            "Student Performance Data"
        )

        data_window.geometry(
            "1000x500"
        )

        text = tk.Text(
            data_window,
            font=("Consolas", 10)
        )

        text.pack(
            fill="both",
            expand=True
        )

        text.insert(
            tk.END,
            "STUDENT DATA\n"
        )

        text.insert(
            tk.END,
            "=" * 90 + "\n"
        )

        text.insert(
            tk.END,
            student_df.to_string(
                index=False
            )
        )

        text.insert(
            tk.END,
            "\n\nMARKS DATA\n"
        )

        text.insert(
            tk.END,
            "=" * 90 + "\n"
        )

        text.insert(
            tk.END,
            marks_df.to_string(
                index=False
            )
        )

        text.insert(
            tk.END,
            "\n\nATTENDANCE DATA\n"
        )

        text.insert(
            tk.END,
            "=" * 90 + "\n"
        )

        text.insert(
            tk.END,
            attendance_df.to_string(
                index=False
            )
        )


    # =====================================================
    # BUTTON FRAME
    # =====================================================

    button_frame = tk.Frame(
        window,
        bg="white"
    )

    button_frame.pack(
        pady=5
    )


    # =====================================================
    # SUBJECT GRAPH BUTTON
    # =====================================================

    tk.Button(
        button_frame,
        text="SUBJECT-WISE GRAPH",
        command=show_subject_graph,
        width=25,
        bg="#2874A6",
        fg="white",
        font=("Segoe UI", 11, "bold"),
        cursor="hand2"
    ).pack(
        pady=4
    )


    # =====================================================
    # STUDENT PERFORMANCE BUTTON
    # =====================================================

    tk.Button(
        button_frame,
        text="STUDENT PERFORMANCE",
        command=show_student_graph,
        width=25,
        bg="#1F4E79",
        fg="white",
        font=("Segoe UI", 11, "bold"),
        cursor="hand2"
    ).pack(
        pady=4
    )


    # =====================================================
    # ATTENDANCE BUTTON
    # =====================================================

    tk.Button(
        button_frame,
        text="ATTENDANCE ANALYSIS",
        command=show_attendance_graph,
        width=25,
        bg="#148F77",
        fg="white",
        font=("Segoe UI", 11, "bold"),
        cursor="hand2"
    ).pack(
        pady=4
    )


    # =====================================================
    # LOW ATTENDANCE BUTTON
    # =====================================================

    tk.Button(
        button_frame,
        text="LOW ATTENDANCE ALERT",
        command=show_low_attendance,
        width=25,
        bg="#C0392B",
        fg="white",
        font=("Segoe UI", 11, "bold"),
        cursor="hand2"
    ).pack(
        pady=4
    )


    # =====================================================
    # TOP PERFORMER BUTTON
    # =====================================================

    tk.Button(
        button_frame,
        text="TOP PERFORMER",
        command=show_top_performer,
        width=25,
        bg="#7D3C98",
        fg="white",
        font=("Segoe UI", 11, "bold"),
        cursor="hand2"
    ).pack(
        pady=4
    )


    # =====================================================
    # VIEW COMPLETE DATA BUTTON
    # =====================================================

    tk.Button(
        button_frame,
        text="VIEW COMPLETE DATA",
        command=show_data,
        width=25,
        bg="#34495E",
        fg="white",
        font=("Segoe UI", 11, "bold"),
        cursor="hand2"
    ).pack(
        pady=6
    )

# =========================================================
# STUDENT RESULT REPORT
# =========================================================

def open_student_report():

    window = tk.Toplevel(root)

    window.title("Student Result Report")
    window.geometry("1200x750")
    window.resizable(True, True)

    set_background(window, 1200, 750)

    tk.Label(
        window,
        text="STUDENT RESULT REPORT",
        font=("Segoe UI", 24, "bold"),
        fg="white",
        bg="#1F4E79",
        padx=20,
        pady=8
    ).pack(pady=(25, 20))

    # Roll Number

    search_frame = tk.Frame(
        window,
        bg="white",
        padx=20,
        pady=15
    )

    search_frame.pack()

    tk.Label(
        search_frame,
        text="Enter Roll No:",
        font=("Segoe UI", 12, "bold"),
        bg="white"
    ).grid(row=0, column=0, padx=10)

    roll_entry = tk.Entry(
        search_frame,
        width=15,
        font=("Segoe UI", 12)
    )

    roll_entry.grid(
        row=0,
        column=1,
        padx=10
    )

    result_frame = tk.Frame(
        window,
        bg="white",
        padx=30,
        pady=20
    )

    result_frame.pack(
        pady=20,
        fill="both",
        expand=True
    )

    def generate_report():

        try:
            roll_no = int(roll_entry.get())

        except ValueError:

            messagebox.showerror(
                "Error",
                "Please enter a valid Roll No"
            )

            return

        student = search_student(roll_no)
        marks = search_marks(roll_no)
        attendance = search_attendance(roll_no)

        if student is None:

            messagebox.showerror(
                "Not Found",
                "Student not found"
            )

            return

        if marks is None:

            messagebox.showerror(
                "No Marks",
                "Marks not available for this student"
            )

            return

        # Student information

        name = student[2]
        department = student[3]
        semester = student[4]

        python = marks[2]
        java = marks[3]
        dbms = marks[4]
        maths = marks[5]
        computer = marks[6]

        total = (
            python +
            java +
            dbms +
            maths +
            computer
        )

        percentage = total / 5

        if percentage >= 90:
            grade = "A+"
        elif percentage >= 80:
            grade = "A"
        elif percentage >= 70:
            grade = "B"
        elif percentage >= 60:
            grade = "C"
        elif percentage >= 50:
            grade = "D"
        else:
            grade = "F"

        result = (
            "PASS"
            if all(
                mark >= 35
                for mark in [
                    python,
                    java,
                    dbms,
                    maths,
                    computer
                ]
            )
            else "FAIL"
        )

        # Attendance

        if attendance:

            attendance_percentage = (
                attendance[4]
                if len(attendance) >= 5
                else (
                    attendance[3] /
                    attendance[2]
                ) * 100
            )

        else:

            attendance_percentage = 0

        # Clear old result

        for widget in result_frame.winfo_children():
            widget.destroy()

        # Student details

        tk.Label(
            result_frame,
            text=f"Name: {name}",
            font=("Segoe UI", 13, "bold"),
            bg="white"
        ).pack(anchor="w")

        tk.Label(
            result_frame,
            text=f"Roll No: {roll_no}",
            font=("Segoe UI", 13),
            bg="white"
        ).pack(anchor="w")

        tk.Label(
            result_frame,
            text=f"Department: {department}",
            font=("Segoe UI", 13),
            bg="white"
        ).pack(anchor="w")

        tk.Label(
            result_frame,
            text=f"Semester: {semester}",
            font=("Segoe UI", 13),
            bg="white"
        ).pack(anchor="w")

        tk.Label(
            result_frame,
            text="-" * 70,
            bg="white"
        ).pack()

        # Marks

        marks_text = (
            f"Python       : {python}\n"
            f"Java         : {java}\n"
            f"DBMS         : {dbms}\n"
            f"Maths        : {maths}\n"
            f"Computer     : {computer}\n\n"
            f"Total        : {total} / 500\n"
            f"Percentage   : {percentage:.2f}%\n"
            f"Grade        : {grade}\n"
            f"Result       : {result}\n"
            f"Attendance   : {attendance_percentage:.2f}%"
        )

        tk.Label(
            result_frame,
            text=marks_text,
            font=("Consolas", 12, "bold"),
            bg="white",
            justify="left"
        ).pack(anchor="w", pady=10)

    tk.Button(
        search_frame,
        text="GENERATE REPORT",
        command=generate_report,
        width=20,
        bg="#1F4E79",
        fg="white",
        font=("Segoe UI", 11, "bold"),
        cursor="hand2"
    ).grid(
        row=0,
        column=2,
        padx=10
    )
# =========================================================
# DASHBOARD
# =========================================================

def open_dashboard():

    dashboard = tk.Toplevel(root)

    dashboard.title(
        "Student Management System - Dashboard"
    )

    dashboard.geometry("1400x850")
    dashboard.resizable(True, True)

    set_background(
        dashboard,
        1400,
        850
    )

    # =========================================================
    # TITLE
    # =========================================================

    tk.Label(
        dashboard,
        text="STUDENT MANAGEMENT SYSTEM",
        font=("Segoe UI", 25, "bold"),
        fg="white",
        bg="#1F4E79",
        padx=20,
        pady=8
    ).pack(
        pady=(30, 5)
    )

    # =========================================================
    # DASHBOARD TITLE
    # =========================================================

    tk.Label(
        dashboard,
        text="DASHBOARD",
        font=("Segoe UI", 17, "bold"),
        fg="white",
        bg="#333333",
        padx=15,
        pady=5
    ).pack(
        pady=(5, 25)
    )

    # =========================================================
    # STUDENTS
    # =========================================================

    tk.Button(
        dashboard,
        text="STUDENTS\nManagement",
        command=open_student_management,
        font=("Segoe UI", 16, "bold"),
        width=20,
        height=2,
        bg="#1F4E79",
        fg="white",
        bd=0,
        cursor="hand2"
    ).place(
        relx=0.35,
        rely=0.35,
        anchor="center"
    )

    # =========================================================
    # MARKS
    # =========================================================

    tk.Button(
        dashboard,
        text="MARKS\nResults",
        command=open_marks,
        font=("Segoe UI", 16, "bold"),
        width=20,
        height=2,
        bg="#2874A6",
        fg="white",
        bd=0,
        cursor="hand2"
    ).place(
        relx=0.65,
        rely=0.35,
        anchor="center"
    )

    # =========================================================
    # ATTENDANCE
    # =========================================================

    tk.Button(
        dashboard,
        text="ATTENDANCE\nManagement",
        command=open_attendance,
        font=("Segoe UI", 16, "bold"),
        width=20,
        height=2,
        bg="#148F77",
        fg="white",
        bd=0,
        cursor="hand2"
    ).place(
        relx=0.35,
        rely=0.52,
        anchor="center"
    )

    # =========================================================
    # REPORTS
    # =========================================================

    tk.Button(
        dashboard,
        text="REPORTS\nAnalysis",
        command=open_reports,
        font=("Segoe UI", 16, "bold"),
        width=20,
        height=2,
        bg="#7D3C98",
        fg="white",
        bd=0,
        cursor="hand2"
    ).place(
        relx=0.65,
        rely=0.52,
        anchor="center"
    )

    # =========================================================
    # PREDICTION
    # =========================================================

    tk.Button(
        dashboard,
        text="PREDICTION\nAnalysis",
        command=open_prediction,
        font=("Segoe UI", 16, "bold"),
        width=20,
        height=2,
        bg="#8E44AD",
        fg="white",
        bd=0,
        cursor="hand2"
    ).place(
        relx=0.35,
        rely=0.69,
        anchor="center"
    )

    # =========================================================
    # STUDENT RESULT REPORT
    # =========================================================

    tk.Button(
        dashboard,
        text="STUDENT RESULT\nREPORT",
        command=open_student_report,
        font=("Segoe UI", 16, "bold"),
        width=20,
        height=2,
        bg="#34495E",
        fg="white",
        bd=0,
        cursor="hand2"
    ).place(
        relx=0.65,
        rely=0.69,
        anchor="center"
    )

# =========================================================
# LOGIN
# =========================================================

def login():

    username = username_entry.get()
    password = password_entry.get()

    if username == "admin" and password == "1234":

        open_dashboard()

    else:

        messagebox.showerror(
            "Login",
            "Invalid Username or Password"
        )
# =========================================================
# START APPLICATION
# =========================================================

show_landing_page()

# =========================================================
# RUN
# =========================================================

root.mainloop()
