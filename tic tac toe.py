import tkinter as tk

class tic_tac_toe:

    def __init__(self,root,mode="2"):
        self.root = root
        self.mode = mode
        self.root.title("tic tac toe")
        self.current_player = "1"

    def widgets(self):
        for i in range(3):
            for j in range(3):
                button = tk.Button(root,)
                button.grid(row=i,column=j)

def game(players):
    game_window = tk.Tk()
    game_window.mainloop()

if __name__ == "__main__":

    root = tk.Tk()
    root.geometry("250x250")

    welcome = tk.Label(root,
                    text="Welcome to tic tac toe!",
                    font=("Comic Sans MS", 15)
                    )

    welcome.grid(row=0,column=0,padx=15)

    single_player = tk.Button(root,
                    text="Single Player",
                    font=("Comic Sans MS", 15),
                    command=lambda:game("1")
                    )

    single_player.grid(row=1,column=0)

    multiplayer = tk.Button(root,
                    text="Multiplayer",
                    font=("Comic Sans MS", 15),
                    command=lambda:game("2")
                    )

    multiplayer.grid(row=2,column=0,pady=15)

    Exit = tk.Button(root,
                    text="Exit",
                    font=("Comic Sans MS", 15)

                    )

    Exit.grid(row=3,column=0)


    root.mainloop()