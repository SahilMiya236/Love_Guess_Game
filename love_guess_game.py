import tkinter as tk
from tkinter import PhotoImage

# window
root = tk.Tk()
root.title("Love Guessing Game")
root.geometry("477x600")

# bg image
image = PhotoImage(file="guess/Screenshot 2026-05-16 231418.png")
image_label = tk.Label(root, image=image)
image_label.place(relheight=1, relwidth=1)

# game introduction
label = tk.Label(
    root,
    text="Welcome to the Love Guessing Game!\nTry to guess the name of my love. You can enter a full name or just the first name.",
    font=("Arial", 10),
    wraplength=400,
    justify="center"
)
label.pack(pady=20)

# entry box
entry = tk.Entry(root, font=("Arial", 14))
entry.pack(pady=10)

# output label
output = tk.Label(root, text="", font=("Arial", 12), fg="blue")
output.pack(pady=10)

# check function
def check_guess(event=None):   # event=None lets it work with both button and Enter
    guess = entry.get().strip().lower()
    if guess in ["united", "manchester united", "man u", "man utd"]:
        output.config(text="Correct! That's right! My love is Manchester United!")
    else:
        output.config(text="Wrong guess! Try again.")
    entry.delete(0, tk.END)  # clear the entry box after each guess

# button
button = tk.Button(root, text="Submit Guess", command=check_guess)
button.pack(pady=10)

# bind Enter key to the same function
root.bind('<Return>', check_guess)

root.mainloop()
