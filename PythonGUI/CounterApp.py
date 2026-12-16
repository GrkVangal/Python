import tkinter as tk  # Εισαγωγή της βιβλιοθήκης Tkinter
from tkinter import ttk  # Εισαγωγή στοιχείων γραφικού περιβάλλοντος


class Counter:  # Δημιουργία της κλάσης Counter

    def __init__(self, root):  # Κατασκευαστής της κλάσης

        self.value = 0  # Αρχική κατάσταση του μετρητή

        root.title("Counter App")  # Τίτλος παραθύρου
        root.geometry("400x300")  # Πλάτος και ύψος σε pixels
        root.configure(bg="#111827")  # Χρώμα φόντου
        root.resizable(False, False)  # Απαγόρευση αλλαγής μεγέθους

        # Δημιουργία τίτλου με μεγάλη, έντονη γραμματοσειρά
        tk.Label(root, text="APP", font=("Arial", 24, "bold"), bg="#111827", fg="white").pack(pady=20)

        frame = tk.Frame(root, bg="#1f2937")  # Δημιουργία πλαισίου
        frame.pack(padx=25, fill="x")  # Οριζόντιο περιθώριο και γέμισμα πλάτους

        # Δημιουργία Label για την εμφάνιση του αριθμού
        self.label = tk.Label(frame, text="0", font=("Arial", 55, "bold"), bg="#1f2937", fg="#4ade80")
        self.label.pack()  # Εμφάνιση του αριθμού μέσα στο πλαίσιο

        # Δημιουργία Label για την εμφάνιση του μηνύματος
        self.message = tk.Label(frame, text="Μηδέν!", font=("Arial", 12), bg="#1f2937", fg="#4ade80")
        self.message.pack(pady=(0, 20))  # Περιθώριο 0 πάνω και 20 κάτω

        buttons = tk.Frame(root, bg="#111827")  # Δημιουργία πλαισίου κουμπιών
        buttons.pack(pady=25)  # Εμφάνιση πλαισίου με κάθετο περιθώριο

        # Κουμπί αύξησης στην πρώτη στήλη
        ttk.Button(buttons, text="+1", command=self.increment, width=10).grid(row=0, column=0, padx=5)

        # Κουμπί μείωσης στη δεύτερη στήλη
        ttk.Button(buttons, text="-1", command=self.decrement, width=10).grid(row=0, column=1, padx=5)

        # Κουμπί μηδενισμού στην τρίτη στήλη
        ttk.Button(buttons, text="RESET", command=self.reset, width=10).grid(row=0, column=2, padx=5)


    def increment(self):  # Μέθοδος αύξησης του μετρητή
        self.value += 1  # Αύξηση της τιμής κατά 1
        self.update_display()  # Ενημέρωση της εμφάνισης


    def decrement(self):  # Μέθοδος μείωσης του μετρητή
        self.value -= 1  # Μείωση της τιμής κατά 1
        self.update_display()  # Ενημέρωση της εμφάνισης


    def reset(self):  # Μέθοδος μηδενισμού του μετρητή
        self.value = 0  # Επαναφορά της τιμής στο μηδέν
        self.update_display()  # Ενημέρωση της εμφάνισης


    def update_display(self):  # Μέθοδος ενημέρωσης του γραφικού περιβάλλοντος

        color = "#4ade80" if self.value >= 0 else "#f87171"  # Επιλογή πράσινου ή κόκκινου

        # Επιλογή μηνύματος ανάλογα με την τιμή του μετρητή
        if self.value >= 10: message = "Μπράβο! Έφτασες τουλάχιστον το 10!"  # Από 10 και πάνω
        elif self.value > 0: message = "Συνέχισε έτσι! Θετική τιμή!"  # Από 1 έως 9
        elif self.value == 0: message = "Βρίσκεσαι στο μηδέν!"  # Ακριβώς μηδέν
        elif self.value <= -10: message = "Προσοχή! Πολύ χαμηλή τιμή!"  # Από -10 και κάτω
        else: message = "Προσοχή! Αρνητική τιμή!"  # Από -9 έως -1

        self.label.config(text=str(self.value), fg=color)  # Ενημέρωση αριθμού και χρώματος
        self.message.config(text=message, fg=color)  # Ενημέρωση μηνύματος και χρώματος


root = tk.Tk()  # Δημιουργία του κεντρικού παραθύρου
Counter(root)  # Δημιουργία αντικειμένου της κλάσης Counter
root.mainloop()  # Διατήρηση παραθύρου και διαχείριση συμβάντων