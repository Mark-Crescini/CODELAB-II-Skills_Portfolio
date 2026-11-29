import tkinter as tk
import random

with open("randomJokes.txt", "r", encoding="utf-8") as file:
    jokes = file.readlines()

punchline = ""
bg = "#101820"
card = "#1C2938"
cyan = "#00D7FF"
blue = "#168BCE"
white = "#FFFFFF"
grey = "#AAB8C5"
dark = "#101820"

window = tk.Tk()
window.title("Alexa - Joke Assistant")
window.geometry("550x800")
window.config(bg=bg)
window.resizable(False, False)

header = tk.Frame(window, bg=bg)
header.pack(pady=20)

tk.Label(
    header,
    text="◉",
    font=("Arial", 38, "bold"),
    bg=bg,
    fg=cyan
).pack(side="left", padx=10)

tk.Label(
    header,
    text="alexa",
    font=("Arial", 30, "bold"),
    bg=bg,
    fg=white
).pack(side="left")

tk.Label(
    window,
    text="YOUR SMART JOKE ASSISTANT",
    font=("Arial", 10, "bold"),
    bg=bg,
    fg=cyan
).pack()

welcome = tk.Frame(
    window,
    bg=card,
    width=460,
    height=135
)
welcome.pack(pady=22)
welcome.pack_propagate(False)

tk.Label(
    welcome,
    text="HELLO THERE!",
    font=("Arial", 11, "bold"),
    bg=card,
    fg=cyan
).pack(anchor="w", padx=20, pady=(15, 5))

tk.Label(
    welcome,
    text="How can I make you smile?",
    font=("Arial", 20, "bold"),
    bg=card,
    fg=white
).pack(anchor="w", padx=20)

tk.Label(
    welcome,
    text="Ask Alexa for a joke and enjoy a laugh!",
    font=("Arial", 10),
    bg=card,
    fg=grey
).pack(anchor="w", padx=20, pady=5)

joke_card = tk.Frame(
    window,
    bg=card,
    width=460,
    height=225
)
joke_card.pack(pady=10)
joke_card.pack_propagate(False)

tk.Label(
    joke_card,
    text="✦  YOUR JOKE OF THE DAY  ✦",
    font=("Arial", 11, "bold"),
    bg=card,
    fg=cyan
).pack(pady=(20, 10))

setup_label = tk.Label(
    joke_card,
    text="Say 'Alexa, tell me a joke!'",
    font=("Arial", 16, "bold"),
    bg=card,
    fg=white,
    wraplength=400
)
setup_label.pack(pady=15)

punchline_label = tk.Label(
    joke_card,
    text="Press reveal to discover the punchline",
    font=("Arial", 11),
    bg=card,
    fg=grey,
    wraplength=400
)
punchline_label.pack(pady=10)

def tell_joke():
    global punchline

    if not jokes:
        setup_label.config(text="No jokes available!")
        punchline_label.config(text="")
        punchline = ""
        return

    joke = random.choice(jokes)
    parts = joke.strip().split("?", 1)

    if len(parts) < 2:
        setup_label.config(text="Invalid joke format!")
        punchline_label.config(text="")
        punchline = ""
        return

    setup_label.config(text=parts[0] + "?")
    punchline = parts[1].strip()

    punchline_label.config(
        text="Press reveal to discover the punchline..."
    )

def show_punchline():
    if punchline:
        punchline_label.config(
            text="" + punchline,
            fg=cyan
        )

button_frame = tk.Frame(window, bg=bg)
button_frame.pack()

new_button = tk.Button(
    button_frame,
    text="New Joke",
    font=("Arial", 12, "bold"),
    bg=blue,
    fg=dark,
    width=17,
    pady=12,
    bd=0,
    command=tell_joke
)
new_button.pack(pady=8)

reveal_button = tk.Button(
    window,
    text="Reveal Punchline",
    font=("Arial", 12, "bold"),
    bg=cyan,
    fg=dark,
    width=17,
    pady=12,
    bd=0,
    command=show_punchline
)
reveal_button.pack(pady=8)

quit_button = tk.Button(
    window,
    text="EXIT",
    font=("Arial", 10, "bold"),
    bg=card,
    fg=grey,
    width=15,
    pady=9,
    bd=0,
    command=window.destroy
)
quit_button.pack(pady=8)

tk.Label(
    window,
    text="POWERED BY ALEXA-INSPIRED JOKE ASSISTANT",
    font=("Arial", 8, "bold"),
    bg=bg,
    fg=grey
).pack(side="bottom", pady=15)

window.mainloop()