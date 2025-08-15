import tkinter as tk
from tkinter import messagebox
def check_winner():
    for combo in [[0,1,2],[3,4,5],[6,7,8],
                  [0,3,6],[1,4,7],[2,5,8],
                  [0,4,8],[2,4,6]]:
        if buttons[combo[0]]['text'] == buttons[combo[1]]['text'] == buttons[combo[2]]['text'] != "":
            buttons[combo[0]].config(bg='green')
            buttons[combo[1]].config(bg='green')
            buttons[combo[2]].config(bg='green')
            messagebox.showinfo("Tic Tac Toe", f"Player {buttons[combo[0]]['text']} wins!")
            root.quit()
def button_click(index):
    global player
    if buttons[index]['text'] == "":
        buttons[index]['text'] = player
        check_winner()
        player = 'O' if player == 'X' else 'X'
        label.config(text=f"Player {player}'s turn")
root = tk.Tk()
root.title("Tic Tac Toe")
player = 'X'
buttons = [tk.Button(root, text="", font=('Arial', 24), width=5, height=2,
                     command=lambda i=i: button_click(i)) for i in range(9)]
for i, button in enumerate(buttons):
    button.grid(row=i//3, column=i%3)

label = tk.Label(root, text=f"Player {player}'s turn", font=('Arial', 16))
label.grid(row=3, column=0, columnspan=3)
root.mainloop()