import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import csv
import os

# location of the file
FILE_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "studentMarks.txt"
)

students = []

# load student records
def load_students():
    global students
    students = []

    try:
        with open(FILE_PATH, "r", newline="") as file:
            reader = csv.reader(file)
            data = list(reader)

            if not data:
                return

            for row in data[1:]:
                if len(row) == 6:
                    students.append({
                        "code": row[0].strip(),
                        "name": row[1].strip(),
                        "mark1": int(row[2]),
                        "mark2": int(row[3]),
                        "mark3": int(row[4]),
                        "exam": int(row[5])
                    })

    except FileNotFoundError:
        messagebox.showerror(
            "File Error",
            "studentMarks.txt could not be found."
        )

    except (ValueError, csv.Error):
        messagebox.showerror(
            "File Error",
            "The student file contains invalid data."
        )

# to save stucent records
def save_students():
    try:
        with open(FILE_PATH, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([len(students)])

            for student in students:
                writer.writerow([
                    student["code"],
                    student["name"],
                    student["mark1"],
                    student["mark2"],
                    student["mark3"],
                    student["exam"]
                ])

    except OSError as error:
        messagebox.showerror("Save Error", str(error))

# calculating results
def calculate_results(student):
    coursework = (
        student["mark1"]
        + student["mark2"]
        + student["mark3"]
    )

    total = coursework + student["exam"]
    percentage = (total / 160) * 100

    if percentage >= 70:
        grade = "A"
    elif percentage >= 60:
        grade = "B"
    elif percentage >= 50:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "F"

    return coursework, total, percentage, grade

# format of student details
def student_details(student):
    coursework, total, percentage, grade = calculate_results(student)

    return (
        student["name"],
        student["code"],
        coursework,
        student["exam"],
        total,
        f"{percentage:.2f}%",
        grade
    )

# displaying students
def display_students(records=None):
    if records is None:
        records = students

    for item in tree.get_children():
        tree.delete(item)

    for student in records:
        tree.insert("", tk.END, values=student_details(student))

    if records:
        average = sum(
            calculate_results(s)[2] for s in records
        ) / len(records)

        summary_label.config(
            text=f"Number of students: {len(records)}     "
                 f"Average percentage: {average:.2f}%"
        )
    else:
        summary_label.config(
            text="Number of students: 0     Average percentage: 0.00%"
        )

# to view all students
def view_all():
    display_students()

# view each individual student
def view_individual():
    code = simpledialog.askstring(
        "Find Student",
        "Enter the student's code:"
    )

    if code is None:
        return

    found = [
        s for s in students
        if s["code"] == code.strip()
    ]

    if found:
        display_students(found)
    else:
        messagebox.showerror(
            "Not Found",
            "Student could not be found."
        )

# highest scoring student
def show_highest():
    if not students:
        messagebox.showinfo(
            "No Students",
            "There are no student records."
        )
        return

    highest = max(
        students,
        key=lambda s: calculate_results(s)[1]
    )

    display_students([highest])

# lowest student score
def show_lowest():
    if not students:
        messagebox.showinfo(
            "No Students",
            "There are no student records."
        )
        return

    lowest = min(
        students,
        key=lambda s: calculate_results(s)[1]
    )

    display_students([lowest])

# sorting students
def sort_students(order):
    sorted_students = sorted(
        students,
        key=lambda s: calculate_results(s)[1],
        reverse=(order == "Descending")
    )

    display_students(sorted_students)

def sort_menu():
    answer = messagebox.askyesnocancel(
        "Sort Students",
        "Choose sorting order:\n\n"
        "YES = Ascending\n"
        "NO = Descending\n"
        "CANCEL = Cancel"
    )

    if answer is True:
        sort_students("Ascending")
    elif answer is False:
        sort_students("Descending")

# add and update student form
def student_form(title, existing=None):
    window = tk.Toplevel(root)
    window.title(title)
    window.geometry("350x390")
    window.resizable(False, False)
    window.transient(root)
    window.grab_set()

    fields = [
        ("Student Code", "code"),
        ("Student Name", "name"),
        ("Coursework Mark 1", "mark1"),
        ("Coursework Mark 2", "mark2"),
        ("Coursework Mark 3", "mark3"),
        ("Examination Mark", "exam")
    ]

    entries = {}

    for label_text, key in fields:
        tk.Label(
            window,
            text=label_text,
            font=("Arial", 10)
        ).pack(pady=(8, 0))

        entry = tk.Entry(window, width=30)
        entry.pack()

        if existing is not None:
            entry.insert(0, str(existing[key]))

        entries[key] = entry

    def save_record():
        try:
            code = entries["code"].get().strip()
            name = entries["name"].get().strip()

            mark1 = int(entries["mark1"].get())
            mark2 = int(entries["mark2"].get())
            mark3 = int(entries["mark3"].get())
            exam = int(entries["exam"].get())

            if not code.isdigit() or not 1000 <= int(code) <= 9999:
                raise ValueError(
                    "Student code must be between 1000 and 9999."
                )

            if not name:
                raise ValueError("Please enter the student's name.")

            if any(mark < 0 or mark > 20 for mark in [mark1, mark2, mark3]):
                raise ValueError(
                    "Coursework marks must be between 0 and 20."
                )

            if exam < 0 or exam > 100:
                raise ValueError(
                    "Examination mark must be between 0 and 100."
                )

            if any(
                s["code"] == code and s is not existing
                for s in students
            ):
                raise ValueError(
                    "This student code already exists."
                )

            record = {
                "code": code,
                "name": name,
                "mark1": mark1,
                "mark2": mark2,
                "mark3": mark3,
                "exam": exam
            }

            if existing is None:
                students.append(record)
                messagebox.showinfo(
                    "Success",
                    "Student added successfully."
                )
            else:
                existing.update(record)
                messagebox.showinfo(
                    "Success",
                    "Student updated successfully."
                )

            save_students()
            display_students()
            window.destroy()

        except ValueError as error:
            messagebox.showerror(
                "Invalid Input",
                str(error)
            )

    # save button
    tk.Button(
        window,
        text="Save Record",
        command=save_record,
        bg="#287A52",
        fg="#102A43",
        width=18,
        font=("Arial", 10, "bold")
    ).pack(pady=15)

# adding a student
def add_student():
    student_form("Add Student")

# selecting a student
def get_selected_student():
    selected = tree.selection()

    if not selected:
        messagebox.showwarning(
            "Selection Required",
            "Please select a student from the table first."
        )
        return None

    code = str(tree.item(selected[0], "values")[1])

    return next(
        (s for s in students if s["code"] == code),
        None
    )

# to delete a student
def delete_student():
    student = get_selected_student()

    if student is None:
        return

    confirm = messagebox.askyesno(
        "Delete Student",
        f"Are you sure you want to delete {student['name']}?"
    )

    if confirm:
        students.remove(student)
        save_students()
        display_students()

        messagebox.showinfo(
            "Success",
            "Student deleted successfully."
        )

def update_student():
    student = get_selected_student()

    if student is not None:
        student_form("Update Student", student)

# gui design
root = tk.Tk()
root.title("Student Management System")
root.geometry("1050x600")
root.configure(bg="#EAF0F6")

# title
title_label = tk.Label(
    root,
    text="STUDENT MANAGEMENT SYSTEM",
    font=("Arial", 22, "bold"),
    bg="#243B55",
    fg="white",
    pady=15
)

title_label.pack(fill=tk.X)

# buttons for the menu
menu_frame = tk.Frame(
    root,
    bg="#EAF0F6"
)

menu_frame.pack(pady=15)

buttons = [
    ("1. View All", view_all),
    ("2. View Individual", view_individual),
    ("3. Highest Score", show_highest),
    ("4. Lowest Score", show_lowest),
    ("5. Sort Records", sort_menu),
    ("6. Add Student", add_student),
    ("7. Delete Student", delete_student),
    ("8. Update Student", update_student)
]

for i, (text, command) in enumerate(buttons):
    tk.Button(
        menu_frame,
        text=text,
        command=command,
        width=17,
        height=2,
        bg="#287A9F",
        fg="#102A43",
        font=("Arial", 9, "bold"),
        cursor="hand2"
    ).grid(
        row=i // 4,
        column=i % 4,
        padx=5,
        pady=5
    )

# records of the students
table_frame = tk.Frame(root)

table_frame.pack(
    fill=tk.BOTH,
    expand=True,
    padx=15,
    pady=10
)

columns = (
    "Name",
    "Code",
    "Coursework",
    "Exam",
    "Total",
    "Percentage",
    "Grade"
)

tree = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings",
    height=12
)

for column in columns:
    tree.heading(column, text=column)
    tree.column(
        column,
        width=130,
        anchor=tk.CENTER
    )

tree.pack(
    side=tk.LEFT,
    fill=tk.BOTH,
    expand=True
)

# srollbar
scrollbar = ttk.Scrollbar(
    table_frame,
    orient=tk.VERTICAL,
    command=tree.yview
)

tree.configure(
    yscrollcommand=scrollbar.set
)

scrollbar.pack(
    side=tk.RIGHT,
    fill=tk.Y
)

# class summary
summary_label = tk.Label(
    root,
    text="",
    font=("Arial", 12, "bold"),
    bg="#EAF0F6",
    fg="#243B55"
)

summary_label.pack(pady=12)

# to start
load_students()
display_students()

root.mainloop()