import tkinter as tk
import time

root = tk.Tk()
root.title("Clock")
root.geometry("400x100")
root.resizable(False, False)
root.configure(bg="orange")

def timee():

    the_time = time.strftime("%H:%M:%S %p")
    current_time.config(text=the_time)

    current_time.after(1000,timee)

current_time = tk.Label(root,
                        font=("Comic Sans MS", 24, "bold"))

current_time.pack()

timee()

root.mainloop()