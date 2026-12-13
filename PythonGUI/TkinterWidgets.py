import tkinter as tk
from tkinter import ttk

window = tk.Tk()

combo = ttk.Combobox(window,values=["Choice 1","Choice 2","Choice 3"])
combo.current(0)
combo.pack(pady=5)

spin = ttk.Spinbox(window,from_=0,to=10)
spin.pack(pady=5)

scale =ttk.Scale(window,from_=0,to=100,orient="horizontal")
scale.pack(pady=5)

progress =ttk.Progressbar(window,length=200,mode="determinate")
progress.pack(pady=5)
progress ['value'] = 50

seperator = ttk.Separator(window,orient="horizontal")
seperator.pack(fill='x',pady=10)


window.mainloop()