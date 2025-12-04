import tkinter as tk
from tkinter import messagebox

class TicTacToe:
    def __init__(self):
        self.board = [["","",""],["","",""],["","",""]]
        self.window = tk.Tk()
        self.current_player ="X"
        width=self.window.winfo_screenwidth()
        height=self.window.winfo_screenheight()
        self.window.geometry("%dx%d" % (width,height))
        self.window.title("Tic Tac Toe")
        self.buttons = []
        frame=tk.Frame(self.window,highlightbackground="orange red",highlightthickness=2,highlightcolor="orange red")
        frame.place(x=500,y=130)
        for i in range(3):
            row = []
            for j in range(3):
                button_frame = tk.Frame(frame, highlightbackground="orange red", highlightthickness=3, bd=0)
                button_frame.grid(row=i, column=j)
                button = tk.Button(button_frame,text="", font=("Consolas", 60, "bold"),foreground="blue",bd=0, width=4, height=1,command=lambda i=i, j=j: self.make_move(i, j))
                button.grid(row=i, column=j)
                row.append(button)
            self.buttons.append(row)
        
    def make_move(self, row, col):
        if self.board[row][col] == "":
            self.board[row][col] = self.current_player
            self.buttons[row][col].config(text=self.current_player)
            if self.check_winner(self.current_player):
                messagebox.showinfo("Game Over", f"Player {self.current_player} wins!\nCongrats Player {self.current_player}!")
                self.show_endgame_buttons()
            elif self.is_board_full():
                messagebox.showinfo("Game Over", "It's a draw!")
                self.show_endgame_buttons()
            else:
                self.current_player = "O" if self.current_player == "X" else "X"
    def show_endgame_buttons(self):
        btnframe=tk.Frame(self.window,highlightbackground="red3",highlightthickness=2,highlightcolor="red3")
        btnframe.place(x=650, y=680)
        restart = tk.Button(btnframe,cursor="hand2",bg="red3",bd=0,fg="white",activebackground="white",activeforeground="red3",font=("Consolas",18,"bold"), text="Restart", command=self.restart_game)
        restart.grid()
        extframe=tk.Frame(self.window,highlightbackground="red3",highlightthickness=2,highlightcolor="red3")
        extframe.place(x=850, y=680)
        ext = tk.Button(extframe,cursor="hand2",bg="red3",bd=0,fg="white",activebackground="white",activeforeground="red3",font=("Consolas",18,"bold"), text="Exit", command=self.exit_game)
        ext.grid()
    def restart_game(self):
        self.current_player = "X"
        self.board = [["","",""],["","",""],["","",""]]
        for row in self.buttons:
            for button in row:
                button.config(text="")
    def exit_game(self):
        self.window.destroy()
    def check_winner(self, player):
        for i in range(3):
            if self.board[i][0] == self.board[i][1] == self.board[i][2] == player:
                return True
            if self.board[0][i] == self.board[1][i] == self.board[2][i] == player:
                return True
        if self.board[0][0] == self.board[1][1] == self.board[2][2] == player:
            return True
        if self.board[0][2] == self.board[1][1] == self.board[2][0] == player:
            return True
        return False
    
    def is_board_full(self):
        for row in self.board:
            if "" in row:
                return False
        return True
    def run(self):
        self.window.mainloop()

game = TicTacToe()
game.run()
