import tkinter as tk  
import random


choices = {"r":"Rock","p":"Paper","s":"Scissors"}
wins = {("r","s"),("s","p"),("p","r")}


def play(pl_choice):
    cp_choice = random.choice(list(choices))

    if pl_choice == cp_choice:
            result = "Draw"
    
    elif (pl_choice,cp_choice) in wins:
        result = "You win!"
    else:
        result = "You lost!"

    pl_label.config(text=f"You: {choices[pl_choice]}")
    cp_label.config(text=f"Computer: {choices[cp_choice]}")
    res_label.config(text=f"Result: {result}")

root = tk.Tk()   
w = 800
h = 400

title = tk.Label(root,text= "ROCK, PAPER, SCISSORS")
title.grid(row=0, column=0, columnspan=3, pady=20)

root.title("Rock, Paper, Scissors")  
root.geometry(f"{w}x{h}")
root.resizable(width=False, height=False)  

rock = tk.Button(root,
    text="Rock",
    width=25,
    height=5,
    command= lambda: play("r")
)
paper = tk.Button(root,
    text="Paper",
    width=25,
    height=5,
    command = lambda: play("p")
)

scissors = tk.Button(root,
    text="Scissors",
    width=25,
    height=5,
    command= lambda: play("s")
)

myquit = tk.Button(root,text = "quit", width = 5, height = 3, command= root.destroy)


pl_label = tk.Label(root,text= "You: -")
cp_label = tk.Label(root,text= "Computer: -")
res_label = tk.Label(root,text = "")

rock.grid(row=1, column=0, padx=10)
paper.grid(row=1, column=1, padx=10)
scissors.grid(row=1, column=2, padx=10)

pl_label.grid(row=2, column=0, columnspan=3, pady=5)
cp_label.grid(row=3, column=0, columnspan=3, pady=5)
res_label.grid(row=4, column=0, columnspan=3, pady=10)

myquit.grid(row=5, column=1, pady=10)


root.mainloop()