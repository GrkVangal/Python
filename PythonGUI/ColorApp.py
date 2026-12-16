
import tkinter as tk
import random

class ColorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Color Changer")
        self.root.geometry("300x200")

        self.label = tk.Label(
            root,
            text="Press the button!",
            font=("Arial", 14)
        )
        self.label.pack(pady=20)

        self.button = tk.Button(
            root,
            text="Change color",
            command=self.change_color
        )
        self.button.pack()

    def change_color(self):
        color = random.choice(
            ["red", "blue", "green", "yellow", "purple"]
        )
        self.root.config(bg=color)
        self.label.config(bg=color)

root = tk.Tk()
app = ColorApp(root)
root.mainloop()
