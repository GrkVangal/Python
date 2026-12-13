import tkinter as tk

def h():
    name = entry.get()
    label.config(text=f"Hello, {name}!", font=("Arial", 22))

root = tk.Tk()
root.title("Greeting")
root.geometry("400x250")

entry = tk.Entry(root, font=("Arial", 18), width=20)
entry.pack(pady=10)

btn = tk.Button(root, text="Greet me", command=h, font=("Arial", 16))
btn.pack(pady=5)

label = tk.Label(root, text="", font=("Arial", 22))
label.pack(pady=10)

root.mainloop()