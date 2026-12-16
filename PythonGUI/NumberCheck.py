
import tkinter as tk
from tkinter import ttk

def check_number():
    try:
        value = int(entry.get())

        color = "green" if value >= 0 else "red"

        if value >= 10:
            message = "The value is too Large!"
        elif value > 0:
            message = "Positive Value"
        elif value == 0:
            message = "You are at Zero!"
        elif value <= -10:
            message = "The value is too small"
        else:
            message = "Negative Value!"

        label.config(text=message, foreground=color)

    except ValueError:
        label.config(text="Please enter a valid number!", foreground="red")


root = tk.Tk()
root.title("Check Number")
root.geometry("400x300")

entry = ttk.Entry(root)
entry.pack(pady=10)

button = ttk.Button(root, text="Check", command=check_number)
button.pack()

label = tk.Label(root, text="", font=("Arial", 14))
label.pack(pady=20)

root.mainloop()
