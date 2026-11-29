import tkinter as tk
from tkinter import messagebox
import random

BG = "#15172B"
CARD = "#222641"
PURPLE = "#A18AFF"
WHITE = "#FFFFFF"
DARK_TEXT = "#17172E"
GREEN = "#38D996"
RED = "#FF647C"
GRAY = "#C5C9DF"

score = 0
question_number = 0
attempts = 0
difficulty = ""
DIFFICULTIES = {
    "Easy": (1, 9),
    "Moderate": (10, 99),
    "Advanced": (1000, 9999)
}
root = tk.Tk()
root.title("Math Master - Arithmetic Quiz")
root.geometry("550x680")
root.configure(bg=BG)
root.resizable(False, False)

def clearWindow():
    root.unbind("<Return>")
    for widget in root.winfo_children():
        widget.destroy()

def createLabel(parent, text, size, color=WHITE, weight="normal"):
    return tk.Label(
        parent,
        text=text,
        font=("Arial", size, weight),
        bg=parent["bg"],
        fg=color
    )

def createButton(parent, text, command, color=PURPLE):
    return tk.Button(
        parent,
        text=text,
        command=command,
        font=("Arial", 12, "bold"),
        bg=color,
        fg=DARK_TEXT,
        activebackground="#C0B2FF",
        activeforeground=DARK_TEXT,
        relief="flat",
        bd=0,
        cursor="hand2",
        width=23,
        pady=12
    )

def randomInt():
    minimum, maximum = DIFFICULTIES[difficulty]
    return random.randint(minimum, maximum)

def decideOperation():
    return random.choice(["+", "-"])

def displayMenu():
    clearWindow()
    createLabel(
        root,
        "MATH MASTER",
        28,
        PURPLE,
        "bold"
    ).pack(pady=(55, 10))

    createLabel(
        root,
        "CHALLENGE YOUR BRAIN!",
        12,
        GRAY,
        "bold"
    ).pack(pady=5)

    card = tk.Frame(root, bg=CARD, padx=30, pady=30)
    card.pack(padx=35, pady=30, fill="x")

    createLabel(
        card,
        "SELECT DIFFICULTY",
        18,
        WHITE,
        "bold"
    ).pack(pady=15)

    createButton(
        card, "EASY",
        lambda: startQuiz("Easy"),
        "#63D6A5"
    ).pack(pady=10)

    createButton(
        card, "MODERATE",
        lambda: startQuiz("Moderate"),
        "#FFD166"
    ).pack(pady=10)

    createButton(
        card, "ADVANCED",
        lambda: startQuiz("Advanced"),
        "#FF8C9B"
    ).pack(pady=10)

    createLabel(
        root,
        "10 QUESTIONS  |  100 POINTS",
        11,
        GRAY
    ).pack(pady=10)

def startQuiz(level):
    global score, question_number, difficulty
    difficulty = level
    score = 0
    question_number = 0
    displayProblem()

def displayProblem():
    global num1, num2, operation
    global attempts, answer_entry, feedback_label
    clearWindow()
    attempts = 0
    num1 = randomInt()
    num2 = randomInt()
    operation = decideOperation()

    createLabel(
        root,
        "MATH MASTER",
        24,
        PURPLE,
        "bold"
    ).pack(pady=15)

    createLabel(
        root,
        f"DIFFICULTY: {difficulty.upper()}",
        12,
        GRAY,
        "bold"
    ).pack()

    info = tk.Frame(root, bg=BG)
    info.pack(fill="x", padx=40, pady=20)

    createLabel(
        info,
        f"QUESTION {question_number + 1}/10",
        12,
        WHITE,
        "bold"
    ).pack(side="left")

    createLabel(
        info,
        f"SCORE: {score}/100",
        12,
        GREEN,
        "bold"
    ).pack(side="right")

    card = tk.Frame(
        root,
        bg=CARD,
        padx=25,
        pady=25
    )
    card.pack(fill="x", padx=35, pady=20)

    createLabel(
        card,
        "SOLVE THIS PROBLEM",
        12,
        GRAY,
        "bold"
    ).pack(pady=10)

    createLabel(
        card,
        f"{num1} {operation} {num2} = ?",
        32,
        WHITE,
        "bold"
    ).pack(pady=20)

    createLabel(
        card,
        "Enter your answer:",
        12,
        WHITE
    ).pack(pady=5)

    answer_entry = tk.Entry(
        card,
        font=("Arial", 20, "bold"),
        justify="center",
        bg="#FFFFFF",
        fg=DARK_TEXT,
        insertbackground=DARK_TEXT,
        relief="flat",
        width=15
    )
    answer_entry.pack(pady=12, ipady=8)
    answer_entry.focus_set()

    createButton(
        card,
        "SUBMIT ANSWER",
        checkAnswer,
        PURPLE
    ).pack(pady=12)

    feedback_label = tk.Label(
        root,
        text="You have TWO attempts!",
        font=("Arial", 13, "bold"),
        bg=BG,
        fg=WHITE
    )
    feedback_label.pack(pady=12)

    createButton(
        root,
        "BACK TO MENU",
        goBack,
        "#B7BCE0"
    ).pack(pady=12)
    root.bind("<Return>", lambda event: checkAnswer())

def isCorrect(user_answer):
    if operation == "+":
        correct_answer = num1 + num2
    else:
        correct_answer = num1 - num2
    return user_answer == correct_answer

def checkAnswer():
    global attempts, score, question_number
    try:
        user_answer = int(answer_entry.get())
    except ValueError:
        feedback_label.config(
            text="PLEASE ENTER A VALID NUMBER!",
            fg=RED
        )
        return
    attempts += 1
    if isCorrect(user_answer):
        if attempts == 1:
            score += 10
            feedback_label.config(
                text="CORRECT! +10 POINTS",
                fg=GREEN
            )
        else:
            score += 5
            feedback_label.config(
                text="CORRECT! +5 POINTS",
                fg=GREEN
            )
        question_number += 1
        root.after(1000, nextQuestion)
    else:
        if attempts == 1:
            feedback_label.config(
                text="INCORRECT! TRY AGAIN - ONE MORE CHANCE!",
                fg=RED
            )
            answer_entry.delete(0, tk.END)
            answer_entry.focus_set()
        else:
            feedback_label.config(
                text="INCORRECT! MOVING TO NEXT QUESTION.",
                fg=RED
            )
            question_number += 1
            root.after(1200, nextQuestion)

def nextQuestion():
    if question_number < 10:
        displayProblem()
    else:
        displayResults()

def goBack():
    answer = messagebox.askyesno(
        "Back to Menu",
        "Are you sure you want to return to the menu?\nYour score will be lost."
    )
    if answer:
        displayMenu()

def displayResults():
    clearWindow()
    if score > 90:
        grade = "A+"
        message = "Outstanding performance!"
        grade_color = GREEN
    elif score >= 80:
        grade = "A"
        message = "Excellent work!"
        grade_color = GREEN
    elif score >= 70:
        grade = "B"
        message = "Great job!"
        grade_color = "#63B3ED"
    elif score >= 60:
        grade = "C"
        message = "Good effort!"
        grade_color = "#63B3ED"
    elif score >= 50:
        grade = "D"
        message = "Keep practicing!"
        grade_color = "#FFD166"
    else:
        grade = "F"
        message = "Don't give up!"
        grade_color = RED

    createLabel(
        root,
        "QUIZ COMPLETED!",
        26,
        PURPLE,
        "bold"
    ).pack(pady=35)

    card = tk.Frame(
        root,
        bg=CARD,
        padx=35,
        pady=30
    )
    card.pack(fill="x", padx=40, pady=20)
    createLabel(
        card,
        "YOUR FINAL SCORE",
        14,
        GRAY,
        "bold"
    ).pack(pady=10)
    createLabel(
        card,
        f"{score} / 100",
        38,
        WHITE,
        "bold"
    ).pack(pady=10)
    createLabel(
        card,
        f"GRADE: {grade}",
        25,
        grade_color,
        "bold"
    ).pack(pady=10)
    createLabel(
        card,
        message,
        14,
        WHITE
    ).pack(pady=10)
    createButton(
        root,
        "PLAY AGAIN",
        displayMenu,
        PURPLE
    ).pack(pady=12)
    createButton(
        root,
        "EXIT",
        root.destroy,
        "#B7BCE0"
    ).pack(pady=5)

displayMenu()
root.mainloop()