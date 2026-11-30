import tkinter as tk
from tkinter import messagebox as mb
import random

root = tk.Tk()
root.geometry("625x500")
root.title("Guess the number")

def name():
    mb.askquestion("Hello, " + name_entry.get(),
    "Hello {}, guess a number between 1 - 20".format(name_entry.get))

name_question = tk.Label(root,
         text="Whats your name?",
         font=("Comic Sans MS", 24))

name_question.pack(anchor="nw")

name_entry = tk.Entry(root,
                      font=("Comic Sans MS", 24, "bold"))
name_entry.pack(pady=25,
                anchor="w")

name_entry.bind("<Return>",name())

guess_text = tk.Label(root,
                      text="Guess the number",
                      font=("Comic Sans MS", 24))

guess_text.pack(anchor="w")

guess_entry = tk.Entry(root,
                       font=("Comic Sans MS", 24))

guess_entry.pack(anchor="w",
                 pady=25)

root.mainloop()