#Δημηουργησε ενα παραθυρο με τιτλο <<φορμα γνωριμιας>> με διαστασεις 400χ400.
#Προσθεσε label καλωσορισματος με Arial 22 Italic.
#Προσθεσε entry για ονομα χρηστη.
#Προσθεσε checkbutton  για επιλογη (οσον θελει) αναμεσα σε 5 γλωσσες προγραμματισμου ,& radio button για επιπεδο (αρχαριος,μετριος,προχωρημενος).
#Δημιουργια button με ονομα click,που στο πατημα αλλαζει το label σε <<hi,[ονομα]>>.
#Δημιουργια δευτερου button με ονομα πληροφοριεσ & messages που ευχαριστει.
#Χρηση pack and pady.


import tkinter as tk


window = tk.Tk()
window.title("Φόρμα Γνωριμίας")
window.geometry("400x400")


welcome = tk.Label(
    window,
    text="Καλώς ήρθατε!",
    font=("Arial", 22, "italic")
)
welcome.pack(pady=10)


name_label = tk.Label(window, text="Όνομα χρήστη:")
name_label.pack()

name_entry = tk.Entry(window)
name_entry.pack(pady=5)


languages_label = tk.Label(
    window,
    text="Επιλέξτε γλώσσες προγραμματισμού:"
)
languages_label.pack(pady=5)

languages = ["Python", "Java", "C++", "JavaScript", "C#"]

for language in languages:
    var = tk.IntVar()
    check = tk.Checkbutton(
        window,
        text=language,
        variable=var
    )
    check.pack(anchor="w", padx=120)


level_label = tk.Label(
    window,
    text="Επιλέξτε το επίπεδό σας:"
)
level_label.pack(pady=5)

level = tk.StringVar(value="Αρχάριος")

levels = ["Αρχάριος", "Μέτριος", "Προχωρημένος"]

for item in levels:
    radio = tk.Radiobutton(
        window,
        text=item,
        variable=level,
        value=item
    )
    radio.pack(anchor="w", padx=120)


window.mainloop()






















lbl.pack(pady=30)
root.mainloop()