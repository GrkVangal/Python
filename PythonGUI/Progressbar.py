import tkinter as tk
from tkinter import ttk

window = tk.Tk()

progress = ttk.Progressbar(window,length=300,mode="indeterminate")
progress.pack(pady=20)

def start_progress():
    progress.start(50)

def stop_progress():
    progress.stop()

tk.Button(window,text="Start",command=start_progress).pack()
tk.Button(window, text="Stop",command=stop_progress).pack()
window.mainloop()