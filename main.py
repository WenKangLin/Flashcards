import tkinter as tk
import pandas as pd
import random as rd
BACKGROUND_COLOR = "#B1DDC6"

flashcards = {}
current_card = {}
try:
    data = pd.read_csv("data/words_to_learn.csv")

except FileNotFoundError:
    data = pd.read_csv("data/french_words.csv")
    flashcards = data.to_dict(orient="records")
else:
    flashcards = data.to_dict(orient="records")

def known():
    flashcards.remove(current_card)
    print(len(flashcards))
    data = pd.DataFrame(flashcards)
    data.to_csv("data/words_to_learn.csv", index=False)
    next_card()

def flip_card():
    canvas.itemconfig(card_title, text="English", fill="white")
    canvas.itemconfig(card_word, text=current_card["English"], fill="white")
    canvas.itemconfig(background, image=back)

def next_card():
    global current_card, flip_timer
    window.after_cancel(flip_timer)
    current_card = rd.choice(flashcards)
    canvas.itemconfig(card_title, text="French", fill="black")
    canvas.itemconfig(card_word, text=current_card["French"], fill="black")
    canvas.itemconfig(background, image=card)
    flip_timer = window.after(3000, func=flip_card)

window = tk.Tk()
window.title("Flashcards")
window.config(padx=50, pady=50, bg=BACKGROUND_COLOR)

flip_timer = window.after(3000, func=flip_card)

canvas = tk.Canvas(width=800, height=526)
card = tk.PhotoImage(file="./images/card_front.png")
back = tk.PhotoImage(file="./images/card_back.png")
background = canvas.create_image(400, 263, image = card)
card_title = canvas.create_text(400, 150, text="", font=("Ariel", 40, "italic"), fill="black")
card_word = canvas.create_text(400, 263, text="", font=("Ariel", 60, "bold"), fill="black")
canvas.config(highlightthickness= 0, bg=BACKGROUND_COLOR)
canvas.grid(row=0, column=0, columnspan=2)

right = tk.PhotoImage(file="./images/right.png")
tick = tk.Button(image=right, highlightthickness=0, bg=BACKGROUND_COLOR, fg=BACKGROUND_COLOR, command = known)
tick.grid(row=1, column=0)
wrong = tk.PhotoImage(file="./images/wrong.png")
cross = tk.Button(image=wrong, highlightthickness=0, bg=BACKGROUND_COLOR, fg = BACKGROUND_COLOR, command = next_card)
cross.grid(row=1, column=1)

next_card()

window.mainloop()