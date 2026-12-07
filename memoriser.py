import tkinter as tk
from tkinter import filedialog as fd

root = tk.Tk()
root.title("Memoriser")
root.geometry("750x600")

def open_file():
    input_file = fd.askopenfile(title="Open file")
    if input_file is not None:
        #delete the previous message from list box
        items = input_file.readlines()
        for line in items:
            current_files.insert(tk.END)

title = tk.Label(root,
                 text="Memoriser",
                 font=("Comic Sans MS", 24, "bold"))

title.grid(row=0,column=1,padx=100)

ofile = tk.Button(root,
                  text="Open File",
                  font=("Comic Sans MS", 15),
                  command=open_file)

ofile.grid(row=1,column=0)

nfile = tk.Button(root,
                  text="New File",
                  font=("Comic Sans MS", 15))

nfile.grid(row=2,column=0,pady=25)

dfile = tk.Button(root,
                  text="Delete File",
                  font=("Comic Sans MS", 15))

dfile.grid(row=3,column=0)

sfile = tk.Button(root,
                  text="Save File",
                  font=("Comic Sans MS", 15))

sfile.grid(row=4,column=0,pady=25)

current_files = tk.Listbox(root,
                  width=80,
                  height=30)

current_files.grid(row=2,rowspan=3,column=1)

root.mainloop()