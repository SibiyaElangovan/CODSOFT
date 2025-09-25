import tkinter as tk
from tkinter import messagebox
import copy

# ----------------- Tic-Tac-Toe AI -----------------
HUMAN = "X"
AI = "O"

# Function to check winner
def check_winner(board):
    for row in board:
        if row[0] == row[1] == row[2] != "":
            return row[0]
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] != "":
            return board[0][col]
    if board[0][0] == board[1][1] == board[2][2] != "":
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] != "":
        return board[0][2]
    if all(cell != "" for row in board for cell in row):
        return "Tie"
    return None

# Minimax algorithm
def minimax(board, depth, is_maximizing):
    result = check_winner(board)
    if result == AI:
        return 1
    elif result == HUMAN:
        return -1
    elif result == "Tie":
        return 0

    if is_maximizing:
        best_score = -float("inf")
        for i in range(3):
            for j in range(3):
                if board[i][j] == "":
                    board[i][j] = AI
                    score = minimax(board, depth + 1, False)
                    board[i][j] = ""
                    best_score = max(score, best_score)
        return best_score
    else:
        best_score = float("inf")
        for i in range(3):
            for j in range(3):
                if board[i][j] == "":
                    board[i][j] = HUMAN
                    score = minimax(board, depth + 1, True)
                    board[i][j] = ""
                    best_score = min(score, best_score)
        return best_score

# AI move
def ai_move():
    best_score = -float("inf")
    move = None
    for i in range(3):
        for j in range(3):
            if board[i][j] == "":
                board[i][j] = AI
                score = minimax(board, 0, False)
                board[i][j] = ""
                if score > best_score:
                    best_score = score
                    move = (i, j)
    if move:
        make_move(move[0], move[1], AI)

# Make move function
def make_move(row, col, player):
    if board[row][col] == "":
        board[row][col] = player
        buttons[row][col].config(text=player, state="disabled",
                                 disabledforeground="red" if player == HUMAN else "blue")
        winner = check_winner(board)
        if winner:
            if winner == "Tie":
                messagebox.showinfo("Result", "It's a Tie!")
            else:
                messagebox.showinfo("Result", f"{winner} Wins!")
            play_again()
        elif player == HUMAN:
            ai_move()

# Reset board
def play_again():
    global board
    if messagebox.askyesno("Play Again", "Do you want to play again?"):
        board = [["" for _ in range(3)] for _ in range(3)]
        for i in range(3):
            for j in range(3):
                buttons[i][j].config(text="", state="normal")
    else:
        root.destroy()

# ----------------- GUI Setup -----------------
root = tk.Tk()
root.title("🎮 Tic-Tac-Toe AI")
root.configure(bg="#e0ffe0")
root.geometry("400x450")

title = tk.Label(root, text="Tic-Tac-Toe: You (X) vs AI (O)", font=("Arial", 16, "bold"), bg="#e0ffe0", fg="darkgreen")
title.pack(pady=10)

board = [["" for _ in range(3)] for _ in range(3)]
buttons = [[None for _ in range(3)] for _ in range(3)]

frame = tk.Frame(root, bg="#e0ffe0")
frame.pack()

for i in range(3):
    for j in range(3):
        btn = tk.Button(frame, text="", font=("Arial", 24, "bold"), width=5, height=2,
                        command=lambda r=i, c=j: make_move(r, c, HUMAN), bg="#fffacd")
        btn.grid(row=i, column=j, padx=5, pady=5)
        buttons[i][j] = btn

footer = tk.Label(root, text="Developed with Python + Tkinter | AI uses Minimax", font=("Arial", 9),
                  bg="#e0ffe0", fg="gray")
footer.pack(side="bottom", pady=5)

root.mainloop()

