import tkinter as tk
from tkinter import messagebox
import random

class RPSGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Fair Play RPS")
        self.root.geometry("400x500")
        self.root.configure(bg="#305070") 

        
        self.history = {"Rock": 0, "Paper": 0, "Scissors": 0}
        self.user_score = 0
        self.cpu_score = 0

      
        self.create_widgets()

    def create_widgets(self):
        # Title
        tk.Label(self.root, text="Rock Paper Scissors", font=("Helvetica", 20, "bold"), 
                 bg="#2C3E50", fg="#ECF0F1").pack(pady=20)

        # Score Board
        self.score_label = tk.Label(self.root, text="You: 0 | CPU: 0", font=("Helvetica", 14), 
                                    bg="#2C3E50", fg="#F1C40F")
        self.score_label.pack(pady=10)

        # Result Display
        self.result_text = tk.Label(self.root, text="Choose your weapon!", font=("Helvetica", 12, "italic"), 
                                    bg="#2C3E50", fg="#BDC3C7")
        
        self.result_text.pack(pady=20)

        # Buttons Frame
        btn_frame = tk.Frame(self.root, bg="#2C3E50")
        btn_frame.pack(pady=20)

        # Colorful Buttons
        tk.Button(btn_frame, text="Rock", width=10, bg="#E74C3C", fg="white", font=("bold"),
                  command=lambda: self.play("Rock")).grid(row=0, column=0, padx=5)
        
        tk.Button(btn_frame, text="Paper", width=10, bg="#2ECC71", fg="white", font=("bold"),
                  command=lambda: self.play("Paper")).grid(row=0, column=1, padx=5)
        
        tk.Button(btn_frame, text="Scissors", width=10, bg="#3498DB", fg="white", font=("bold"),
                  command=lambda: self.play("Scissors")).grid(row=0, column=2, padx=5)

        # Reset Button
        tk.Button(self.root, text="Reset Game", command=self.reset, bg="#95A5A6").pack(pady=30)

    def predict_move(self):
        
        most_frequent = max(self.history, key=self.history.get)
        
        # If it's the first round or history is tied, go random
        if sum(self.history.values()) < 3:
            return random.choice(["Rock", "Paper", "Scissors"])
        
        # Strategy: Counter the most frequent move
        counters = {"Rock": "Paper", "Paper": "Scissors", "Scissors": "Rock"}
        return counters[most_frequent]

    def play(self, user_choice):
        cpu_choice = self.predict_move()
        self.history[user_choice] += 1  

        if user_choice == cpu_choice:
            result = "It's a Tie!"
            color = "#BDC3C7"
        elif (user_choice == "Rock" and cpu_choice == "Scissors") or \
             (user_choice == "Paper" and cpu_choice == "Rock") or \
             (user_choice == "Scissors" and cpu_choice == "Paper"):
            result = "You Win! 🎉"
            color = "#2ECC71"
            self.user_score += 1
        else:
            result = "CPU Wins! (It predicted you...)"
            color = "#E74C3C"
            self.cpu_score += 1

        self.result_text.config(text=f"You: {user_choice}\nCPU: {cpu_choice}\n\n{result}", fg=color)
        self.score_label.config(text=f"You: {self.user_score} | CPU: {self.cpu_score}")

    def reset(self):
        self.user_score = 0
        self.cpu_score = 0
        self.history = {"Rock": 0, "Paper": 0, "Scissors": 0}
        self.score_label.config(text="You: 0 | CPU: 0")
        self.result_text.config(text="Game Reset!", fg="#BDC3C7")

if __name__ == "__main__":
    root = tk.Tk()
    game = RPSGame(root)
    root.mainloop()