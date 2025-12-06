from tkinter import *
import pandas
import random

BACKGROUND_COLOR = "#B1DDC6"
current_card = {}
to_learn = {}

# ---------------------------- READING DATA  ------------------------------- #
try:
    data = pandas.read_csv("data/words_to_learn.csv")
except FileNotFoundError:
    original_data = pandas.read_csv("data/french_words.csv")
    to_learn = original_data.to_dict(orient='records')
else:
    to_learn = data.to_dict(orient='records')


# ---------------------------- DISPLAY WORD ------------------------------- #
def next_card():
    global current_card, flip_timer
    window.after_cancel(flip_timer)
    current_card = random.choice(to_learn)
    flash_card_canvas.itemconfig(card_title, text='French', fill='black')
    flash_card_canvas.itemconfig(card_word, text=current_card['French'], fill='black')
    flash_card_canvas.itemconfig(card_image, image=card_front_image)

    flip_timer = window.after(3000, flip_card)


def flip_card():
    flash_card_canvas.itemconfig(card_title, text='English', fill='white')
    flash_card_canvas.itemconfig(card_word, text=current_card['English'], fill='white')
    flash_card_canvas.itemconfig(card_image, image=card_back_image)


# ---------------------------- SAVING LEARNED WORDS ------------------------------- #
def is_known():
    global current_card
    to_learn.remove(current_card)
    new_data = pandas.DataFrame(to_learn)
    new_data.to_csv("data/words_to_learn.csv", index=False)

    next_card()


# ---------------------------- UI SETUP ------------------------------- #
# window
window = Tk()
window.title("Flashy")
window.config(padx=50, pady=50, bg=BACKGROUND_COLOR)

# flashcard canvas
flash_card_canvas = Canvas(width=800, height=526, highlightthickness=0, bg=BACKGROUND_COLOR)
card_front_image = PhotoImage(file="images/card_front.png")
card_back_image = PhotoImage(file="images/card_back.png")
card_image = flash_card_canvas.create_image(400, 263, image=card_front_image)
card_title = flash_card_canvas.create_text(400, 150, text="", fill="black", font=("Arial", 40, "italic"))
card_word = flash_card_canvas.create_text(400, 263, text="", fill="black", font=("Arial", 60, "bold"))
flash_card_canvas.grid(column=0, row=0, columnspan=2)

# ❎ button
unknown_button_image = PhotoImage(file="images/wrong.png")
unknown_button = Button(
    image=unknown_button_image,
    highlightthickness=0,
    borderwidth=0,
    relief="flat",
    bg=BACKGROUND_COLOR,
    activebackground=BACKGROUND_COLOR,
    command=next_card
)
unknown_button.grid(row=1, column=0)

# ✅ button
known_button_image = PhotoImage(file="images/right.png")
known_button = Button(
    image=known_button_image,
    highlightthickness=0,
    borderwidth=0,
    relief="flat",
    bg=BACKGROUND_COLOR,
    activebackground=BACKGROUND_COLOR,
    command=is_known
)
known_button.grid(row=1, column=1)

flip_timer = window.after(3000, flip_card)  # to start the timer immediately when the program starts
next_card()  # show a new card at the start of the program
window.mainloop()  # keeps the window open
