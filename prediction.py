# =========================================================
# STUDENT RECOVERY PREDICTION
# =========================================================

import tkinter as tk
from tkinter import messagebox

import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression


# =========================================================
# LOAD DATASET
# =========================================================

df = pd.read_csv("prediction_data.csv")

print(df)


# =========================================================
# INPUT AND OUTPUT
# =========================================================

X = df[
    [
        "Age",
        "Study Hours",
        "StressLevel"
    ]
]

y = df["RecoveryDays"]


# =========================================================
# TRAIN TEST SPLIT
# =========================================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=1
)


# =========================================================
# CREATE MODEL
# =========================================================

model = LinearRegression()

model.fit(
    X_train,
    y_train
)


# =========================================================
# PREDICTION WINDOW
# =========================================================

def open_prediction():

    window = tk.Toplevel()

    window.title(
        "Student Recovery Prediction"
    )

    window.geometry(
        "600x500"
    )

    window.resizable(
        False,
        False
    )


    # =====================================================
    # TITLE
    # =====================================================

    tk.Label(
        window,
        text="STUDENT RECOVERY PREDICTION",
        font=("Segoe UI", 22, "bold"),
        fg="#7D3C98"
    ).pack(
        pady=25
    )


    # =====================================================
    # FORM
    # =====================================================

    form = tk.Frame(
        window,
        padx=30,
        pady=20
    )

    form.pack()


    # Age

    tk.Label(
        form,
        text="Age:",
        font=("Segoe UI", 12, "bold")
    ).grid(
        row=0,
        column=0,
        padx=10,
        pady=10
    )

    age_entry = tk.Entry(
        form,
        width=25
    )

    age_entry.grid(
        row=0,
        column=1,
        padx=10,
        pady=10
    )


    # Study Hours

    tk.Label(
        form,
        text="Study Hours:",
        font=("Segoe UI", 12, "bold")
    ).grid(
        row=1,
        column=0,
        padx=10,
        pady=10
    )

    study_entry = tk.Entry(
        form,
        width=25
    )

    study_entry.grid(
        row=1,
        column=1,
        padx=10,
        pady=10
    )


    # Stress Level

    tk.Label(
        form,
        text="Stress Level:",
        font=("Segoe UI", 12, "bold")
    ).grid(
        row=2,
        column=0,
        padx=10,
        pady=10
    )

    stress_entry = tk.Entry(
        form,
        width=25
    )

    stress_entry.grid(
        row=2,
        column=1,
        padx=10,
        pady=10
    )


    # =====================================================
    # PREDICT FUNCTION
    # =====================================================

    def predict():

        try:

            age = float(
                age_entry.get()
            )

            study_hours = float(
                study_entry.get()
            )

            stress_level = float(
                stress_entry.get()
            )


            if age <= 0:

                messagebox.showerror(
                    "Error",
                    "Age must be greater than 0"
                )

                return


            if study_hours < 0:

                messagebox.showerror(
                    "Error",
                    "Study hours cannot be negative"
                )

                return


            if stress_level < 0 or stress_level > 10:

                messagebox.showerror(
                    "Error",
                    "Stress level must be between 0 and 10"
                )

                return


            input_data = pd.DataFrame(
                [
                    [
                        age,
                        study_hours,
                        stress_level
                    ]
                ],
                columns=[
                    "Age",
                    "Study Hours",
                    "StressLevel"
                ]
            )


            prediction = model.predict(
                input_data
            )


            recovery_days = prediction[0]


            messagebox.showinfo(
                "Prediction Result",
                f"Predicted Recovery Days:\n\n"
                f"{recovery_days:.2f} Days"
            )


        except ValueError:

            messagebox.showerror(
                "Error",
                "Please enter valid numbers"
            )


    # =====================================================
    # PREDICT BUTTON
    # =====================================================

    tk.Button(
        window,
        text="PREDICT RECOVERY DAYS",
        command=predict,
        width=28,
        bg="#7D3C98",
        fg="white",
        font=("Segoe UI", 12, "bold"),
        cursor="hand2"
    ).pack(
        pady=25
    )