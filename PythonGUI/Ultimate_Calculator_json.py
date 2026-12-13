import tkinter as tk
import json
import os

expression = ""
history_list = []

FILE_NAME = "history.json"


def load_history():
    global history_list

    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r", encoding="utf-8") as file:
                history_list = json.load(file)
        except:
            history_list = []


def save_history():
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(history_list, file, ensure_ascii=False, indent=4)


def animate(btn):
    original_color = btn.cget("bg")
    btn.config(bg="yellow")
    btn.after(150, lambda: btn.config(bg=original_color))


def press(num, btn=None):
    global expression
    expression += str(num)
    input_text.set(expression)
    if btn:
        animate(btn)


def equal(btn=None):
    global expression

    try:
        result = str(eval(expression))

        history_list.append({
            "expression": expression,
            "result": result
        })


        save_history()

        input_text.set(result)
        expression = result

    except:
        input_text.set("Error")
        expression = ""

    if btn:
        animate(btn)


def clear(btn=None):
    global expression
    expression = ""
    input_text.set("")
    if btn:
        animate(btn)


def backspace(btn=None):
    global expression
    expression = expression[:-1]
    input_text.set(expression)
    if btn:
        animate(btn)


def set_theme(theme):
    global theme_bg, theme_fg, btn_color

    if theme == "dark":
        theme_bg = "#1e1e1e"
        theme_fg = "#ffffff"
        btn_color = "#333333"

    elif theme == "blue":
        theme_bg = "#d6e6ff"
        theme_fg = "#002244"
        btn_color = "#99bbff"

    root.configure(bg=theme_bg)
    input_field.configure(bg=theme_bg, fg=theme_fg)
    top_frame.configure(bg=theme_bg)
    btns_frame.configure(bg=theme_bg)
    theme_frame.configure(bg=theme_bg)
    bottom_frame.configure(bg=theme_bg)

    for b in all_buttons:
        b.configure(bg=btn_color, fg=theme_fg)

load_history()


root = tk.Tk()
root.title("Ultimate Calculator")
root.geometry("360x600")
root.resizable(False, False)

theme_bg = "#ffffff"
theme_fg = "#000000"
btn_color = "#dddddd"

input_text = tk.StringVar()

top_frame = tk.Frame(root, bg=theme_bg)
top_frame.pack(pady=10)

input_field = tk.Entry(
    top_frame,
    font=("Arial", 28),
    textvariable=input_text,
    width=12,
    bd=5,
    relief="ridge",
    justify="right",
    bg=theme_bg,
    fg=theme_fg
)
input_field.pack()

theme_frame = tk.Frame(root, bg=theme_bg)
theme_frame.pack(pady=5)

tk.Button(
    theme_frame,
    text="Dark",
    width=6,
    command=lambda: set_theme("dark")
).grid(row=0, column=0, padx=3)

tk.Button(
    theme_frame,
    text="Blue",
    width=6,
    command=lambda: set_theme("blue")
).grid(row=0, column=1, padx=3)

btns_frame = tk.Frame(root, bg=theme_bg)
btns_frame.pack()

buttons = [
    ("7", 0, 0), ("8", 0, 1), ("9", 0, 2), ("÷", 0, 3),
    ("4", 1, 0), ("5", 1, 1), ("6", 1, 2), ("×", 1, 3),
    ("1", 2, 0), ("2", 2, 1), ("3", 2, 2), ("-", 2, 3),
    ("0", 3, 0), (".", 3, 1), ("=", 3, 2), ("+", 3, 3)
]

all_buttons = []

for (text, row, col) in buttons:

    def handler(t=text, b=None):
        if t == "=":
            equal(b)

        elif t in ["+", "-", "×", "÷"]:
            t = t.replace("×", "*").replace("÷", "/")
            press(t, b)

        else:
            press(t, b)

    btn = tk.Button(
        btns_frame,
        text=text,
        font=("Arial", 20),
        width=4,
        height=2,
        bg=btn_color,
        command=lambda t=text, b=None: handler(t, b)
    )

    btn.grid(row=row, column=col, padx=5, pady=5)
    all_buttons.append(btn)


bottom_frame = tk.Frame(root, bg=theme_bg)
bottom_frame.pack(pady=10)

btn_clear = tk.Button(
    bottom_frame,
    text="Clear",
    width=10,
    font=("Arial", 16),
    bg=btn_color,
    command=lambda: clear(btn_clear)
)

btn_clear.grid(row=0, column=0, padx=5)
all_buttons.append(btn_clear)

btn_back = tk.Button(
    bottom_frame,
    text="Back",
    width=10,
    font=("Arial", 16),
    bg=btn_color,
    command=lambda: backspace(btn_back)
)

btn_back.grid(row=0, column=1, padx=5)
all_buttons.append(btn_back)

root.mainloop()