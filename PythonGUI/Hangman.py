"""Hangman with a Tkinter GUI and time-based scoring.

Run:  python hangman.py

Scoring (win only):
    time score   = max(0, 1000 - 10 * seconds_taken)
    lives bonus  = 100 * lives_left
    length bonus = 20 * letters_in_word
A loss scores 0. Total score and best single-game score are saved
to hangman_scores.json next to this file.
"""

import json
import os
import random
import time
import tkinter as tk
from tkinter import messagebox

WORDS = [
    "python", "variable", "function", "compiler", "algorithm", "database",
    "network", "keyboard", "inheritance", "interface", "polymorphism",
    "encapsulation", "framework", "debugger", "recursion", "iterator",
    "exception", "thread", "package", "repository", "developer", "syntax",
    "boolean", "integer", "constructor", "abstract", "lambda", "server",
    "browser", "protocol", "container", "library", "module", "pointer",
]

MAX_WRONG = 6
SCORE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "hangman_scores.json")

BG = "#1e1e2e"
FG = "#cdd6f4"
ACCENT = "#89b4fa"
GOOD = "#a6e3a1"
BAD = "#f38ba8"
BTN = "#313244"


def load_scores():
    try:
        with open(SCORE_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            return int(data.get("total", 0)), int(data.get("best", 0))
    except (OSError, ValueError, json.JSONDecodeError):
        return 0, 0


def save_scores(total, best):
    try:
        with open(SCORE_FILE, "w", encoding="utf-8") as f:
            json.dump({"total": total, "best": best}, f)
    except OSError:
        pass


class HangmanApp:
    def __init__(self, root):
        self.root = root
        root.title("Hangman")
        root.configure(bg=BG)
        root.resizable(False, False)

        self.total_score, self.best_score = load_scores()
        self.timer_job = None
        self.buttons = {}

        self._build_ui()
        root.bind("<Key>", self._on_key)
        self.new_game()

    # ---------- UI ----------
    def _build_ui(self):
        top = tk.Frame(self.root, bg=BG)
        top.pack(padx=20, pady=(15, 5), fill="x")

        self.timer_label = tk.Label(top, text="Time: 0.0s", font=("Helvetica", 14), bg=BG, fg=ACCENT)
        self.timer_label.pack(side="left")
        self.score_label = tk.Label(top, font=("Helvetica", 14), bg=BG, fg=FG)
        self.score_label.pack(side="right")

        self.best_label = tk.Label(self.root, font=("Helvetica", 11), bg=BG, fg=FG)
        self.best_label.pack()

        self.canvas = tk.Canvas(self.root, width=260, height=280, bg=BG, highlightthickness=0)
        self.canvas.pack(pady=5)

        self.word_label = tk.Label(self.root, font=("Courier", 30, "bold"), bg=BG, fg=FG)
        self.word_label.pack(pady=5)

        self.info_label = tk.Label(self.root, font=("Helvetica", 12), bg=BG, fg=FG)
        self.info_label.pack()

        kb = tk.Frame(self.root, bg=BG)
        kb.pack(padx=20, pady=10)
        letters = "abcdefghijklmnopqrstuvwxyz"
        for i, ch in enumerate(letters):
            b = tk.Button(
                kb, text=ch.upper(), width=3, font=("Helvetica", 12, "bold"),
                bg=BTN, fg=FG, activebackground=ACCENT, relief="flat",
                command=lambda c=ch: self.guess(c),
            )
            b.grid(row=i // 9, column=i % 9, padx=2, pady=2)
            self.buttons[ch] = b

        self.new_btn = tk.Button(
            self.root, text="New Game", font=("Helvetica", 12, "bold"),
            bg=ACCENT, fg=BG, relief="flat", command=self.new_game,
        )
        self.new_btn.pack(pady=(0, 15))

    def _draw_figure(self):
        c = self.canvas
        c.delete("all")
        # Gallows
        c.create_line(30, 260, 150, 260, width=4, fill=FG)
        c.create_line(60, 260, 60, 30, width=4, fill=FG)
        c.create_line(60, 30, 170, 30, width=4, fill=FG)
        c.create_line(170, 30, 170, 60, width=3, fill=FG)
        # Body parts appear as wrong guesses grow
        w = self.wrong
        if w >= 1:
            c.create_oval(150, 60, 190, 100, width=3, outline=BAD)
        if w >= 2:
            c.create_line(170, 100, 170, 180, width=3, fill=BAD)
        if w >= 3:
            c.create_line(170, 115, 140, 150, width=3, fill=BAD)
        if w >= 4:
            c.create_line(170, 115, 200, 150, width=3, fill=BAD)
        if w >= 5:
            c.create_line(170, 180, 145, 225, width=3, fill=BAD)
        if w >= 6:
            c.create_line(170, 180, 195, 225, width=3, fill=BAD)

    # ---------- Game logic ----------
    def new_game(self):
        if self.timer_job:
            self.root.after_cancel(self.timer_job)
            self.timer_job = None

        self.word = random.choice(WORDS)
        self.guessed = set()
        self.wrong = 0
        self.game_over = False
        self.start_time = time.time()
        self.elapsed = 0.0

        for b in self.buttons.values():
            b.config(state="normal", bg=BTN)
        self.info_label.config(text=f"Wrong guesses left: {MAX_WRONG}", fg=FG)
        self._refresh()
        self._tick()

    def _refresh(self):
        shown = " ".join(ch.upper() if ch in self.guessed else "_" for ch in self.word)
        self.word_label.config(text=shown)
        self.score_label.config(text=f"Score: {self.total_score}")
        self.best_label.config(text=f"Best game: {self.best_score}")
        self._draw_figure()

    def _tick(self):
        if self.game_over:
            return
        self.elapsed = time.time() - self.start_time
        self.timer_label.config(text=f"Time: {self.elapsed:.1f}s")
        self.timer_job = self.root.after(100, self._tick)

    def _on_key(self, event):
        ch = event.char.lower()
        if len(ch) == 1 and ch.isalpha() and ch.isascii():
            self.guess(ch)

    def guess(self, ch):
        if self.game_over or ch in self.guessed:
            return
        self.guessed.add(ch)
        btn = self.buttons[ch]
        if ch in self.word:
            btn.config(state="disabled", bg=GOOD)
        else:
            btn.config(state="disabled", bg=BAD)
            self.wrong += 1

        left = MAX_WRONG - self.wrong
        self.info_label.config(text=f"Wrong guesses left: {left}")
        self._refresh()

        if all(c in self.guessed for c in self.word):
            self._end_game(won=True)
        elif self.wrong >= MAX_WRONG:
            self._end_game(won=False)

    def calculate_score(self):
        time_score = max(0, 1000 - int(10 * self.elapsed))
        lives_bonus = 100 * (MAX_WRONG - self.wrong)
        length_bonus = 20 * len(self.word)
        return time_score, lives_bonus, length_bonus

    def _end_game(self, won):
        self.game_over = True
        if self.timer_job:
            self.root.after_cancel(self.timer_job)
            self.timer_job = None
        for b in self.buttons.values():
            b.config(state="disabled")

        if won:
            t, l, n = self.calculate_score()
            points = t + l + n
            self.total_score += points
            new_best = points > self.best_score
            if new_best:
                self.best_score = points
            save_scores(self.total_score, self.best_score)
            self._refresh()
            self.info_label.config(text=f"You won! +{points} points", fg=GOOD)
            msg = (
                f"You found '{self.word}' in {self.elapsed:.1f}s!\n\n"
                f"Time score: {t}\n"
                f"Lives bonus: {l}\n"
                f"Length bonus: {n}\n"
                f"Total: +{points}"
            )
            if new_best:
                msg += "\n\nNew best game!"
            messagebox.showinfo("Victory", msg)
        else:
            self.word_label.config(text=" ".join(self.word.upper()))
            self.info_label.config(text=f"You lost! The word was '{self.word}'", fg=BAD)
            save_scores(self.total_score, self.best_score)
            messagebox.showinfo("Game over", f"The word was '{self.word}'.\nNo points this round.")


if __name__ == "__main__":
    root = tk.Tk()
    HangmanApp(root)
    root.mainloop()