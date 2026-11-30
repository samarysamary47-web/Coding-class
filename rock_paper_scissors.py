
import tkinter as tk
import random

root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("452x487")
root.resizable(False, False)
root.configure(bg="orange")

def rock():
    computer_choice = random.choice(["Rock", "Paper", "Scissors"])

    user_label.config(text="You chose: Rock")
    computer_label.config(text="Computer chose: " + computer_choice)

    if computer_choice == "Rock":
        result_label.config(text="It's a Tie!")
    elif computer_choice == "Scissors":
        result_label.config(text="You Win!")
    else:
        result_label.config(text="You Lose!")

def scissors():
    computer_choice = random.choice(["Rock", "Paper", "Scissors"])

    user_label.config(text="You chose: Scissors")
    computer_label.config(text="Computer chose: " + computer_choice)

    if computer_choice == "Scissors":
        result_label.config(text="It's a Tie!")
    elif computer_choice == "Paper":
        result_label.config(text="You Win!")
    else:
        result_label.config(text="You Lose!")

def paper():
    computer_choice = random.choice(["Rock", "Paper", "Scissors"])

    user_label.config(text="You chose: Paper")
    computer_label.config(text="Computer chose: " + computer_choice)

    if computer_choice == "Paper":
        result_label.config(text="It's a Tie!")
    elif computer_choice == "Rock":
        result_label.config(text="You Win!")
    else:
        result_label.config(text="You Lose!")

def scissors():
    computer_choice = random.choice(["Rock", "Paper", "Scissors"])

    user_label.config(text="You chose: Scissors")
    computer_label.config(text="Computer chose: " + computer_choice)

    if computer_choice == "Scissors":
        result_label.config(text="It's a Tie!")
    elif computer_choice == "Paper":
        result_label.config(text="You Win!")
    else:
        result_label.config(text="You Lose!")

def reset():
    user_label.config(text="")
    computer_label.config(text="")
    result_label.config(text="")

title_label = tk.Label(
    root,
    text="Rock Paper Scissors",
    font=("Comic Sans MS", 24, "bold"),
    bg="orange"
)
title_label.pack(pady=15)

button_frame = tk.Frame(root, bg="orange")
button_frame.pack(pady=20)

rock_button = tk.Button(
    button_frame,
    text="Rock",
    font=("Arial", 14),
    width=9,
    command=rock
)
rock_button.pack(pady=5)

paper_button = tk.Button(
    button_frame,
    text="Paper",
    font=("Arial", 14),
    width=9,
    command=paper
)
paper_button.pack(pady=5)

scissors_button = tk.Button(
    button_frame,
    text="Scissors",
    font=("Arial", 14),
    width=9,
    command=scissors
)
scissors_button.pack(pady=5)

user_label = tk.Label(
    root,
    text="",
    font=("Arial", 14),
    bg="orange"
)
user_label.pack(pady=10)

computer_label = tk.Label(
    root,
    text="",
    font=("Arial", 14),
    bg="orange"
)
computer_label.pack(pady=10)

result_label = tk.Label(
    root,
    text="",
    font=("Arial", 18, "bold"),
    bg="orange"
)
result_label.pack(pady=20)

reset_button = tk.Button(
    root,
    text="Reset",
    font=("Arial", 14),
    bg="lightgreen",
    command=reset
)
reset_button.pack(pady=15)

root.mainloop()