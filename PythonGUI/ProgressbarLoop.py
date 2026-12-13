import tkinter as tk
from tkinter import ttk

window = tk.Tk()

progress =ttk.Progressbar(window,length=300,mode="indeterminate")
progress.pack(pady=20)

def move():
    progress["value"] = (progress["value"] + 2) % 100
    window.after(50,move)

move()
window.mainloop()