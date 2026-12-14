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
            current_files.insert(tk.END,line.strip())

def save_file():
    input_file = fd.asksaveasfile(title="Save file")
    if input_file is not None:
        #save the current message from list box

        for line in current_files.get(0,tk.END):
            print(line.strip(),file=input_file)
        current_files.delete(0,tk.END)

def delete_file():
    index = current_files.curselection()
    if index:
        current_files.delete(index)

def add():
    current_files.insert(0,add_button.get())

title = tk.Label(root,
                 text="Memoriser",
                 font=("Comic Sans MS", 24, "bold"))

title.grid(row=0,column=1,padx=100)

ofile = tk.Button(root,
                  text="Open File",
                  font=("Comic Sans MS", 15),
                  command=open_file)

ofile.grid(row=1,column=0)

afile = tk.Button(root,
                  text="Add",
                  font=("Comic Sans MS", 15),
                  command=add)

afile.grid(row=2,column=0,pady=25)

add_button = tk.Entry(root,
                      font=("Times",15))

add_button.grid(row=5,column=0)

dfile = tk.Button(root,
                  text="Delete File",
                  font=("Comic Sans MS", 15),
                  command=delete_file)

dfile.grid(row=3,column=0)

sfile = tk.Button(root,
                  text="Save File",
                  font=("Comic Sans MS", 15),
                  command=save_file)

sfile.grid(row=4,column=0,pady=25)

current_files = tk.Listbox(root,
                  width=80,
                  height=30)

current_files.grid(row=2,rowspan=5,column=1)

root.mainloop()