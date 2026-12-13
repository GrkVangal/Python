# Import tkinter and give it the shorter name 'tk'
import tkinter as tk

# Import ttk, which provides modern-looking Tkinter widgets
from tkinter import ttk


# Create the main application window
window = tk.Tk()

# Set the title displayed at the top of the window
window.title("Tkinter Widgets")

# Set the window dimensions (width x height)
window.geometry("300x300")


# ---------------- COMBOBOX ----------------

# Create a dropdown menu with three choices
combo = ttk.Combobox(
    window,
    values=["Choice 1", "Choice 2", "Choice 3"]
)

# Automatically select the first option (index 0)
combo.current(0)

# Display the dropdown menu in the window
# pady=5 adds 5 pixels of vertical spacing
combo.pack(pady=5)


# ---------------- SPINBOX ----------------

# Create a Spinbox that allows numbers from 0 to 10
spin = ttk.Spinbox(window, from_=0, to=10)

# Display the Spinbox in the window
spin.pack(pady=5)


# ---------------- SCALE ----------------

# Create a horizontal slider from 0 to 100
scale = ttk.Scale(
    window,
    from_=0,
    to=100,
    orient="horizontal"
)

# Display the slider
scale.pack(pady=5)


# ---------------- PROGRESSBAR ----------------

# Create a progress bar with a length of 200 pixels
# determinate means that the progress is measurable
progress = ttk.Progressbar(
    window,
    length=200,
    mode="determinate"
)

# Display the progress bar
progress.pack(pady=5)

# Set the progress bar to 50%
progress["value"] = 50


# ---------------- SEPARATOR ----------------

# Create a horizontal dividing line
separator = ttk.Separator(
    window,
    orient="horizontal"
)

# Display the separator
# fill="x" makes it stretch horizontally
# pady=10 adds vertical spacing around it
separator.pack(fill="x", pady=10)


# Keep the window open and wait for user interaction
window.mainloop()