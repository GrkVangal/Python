import tkinter as tk
from tkinter import ttk
window = tk.Tk()
window.title("Διαχωριστικη γραμμη")
window.geometry("300x400")

button1 = ttk.Button(window, text="Button 1")
button1.pack(side="left",padx=20)

seperator = ttk.Separator(window, orient="vertical")
seperator.pack (side="left",fill="y",padx=10,pady=10)

button2  =ttk.Button(window,text="Button 2")
button2.pack(side="left",padx=20)

window.mainloop()