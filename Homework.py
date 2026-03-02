import tkinter as tk
import random

class RockPaperScissors:
    def __init__(self, master):
        self.master = master
        master.title("Rock Paper Scissors")

        self.user_choice = tk.StringVar()
        self.computer_choice = tk.StringVar()
        self.result_message = tk.StringVar()

        self.user_choice.set("Your Choice: ")
        self.computer_choice.set("Computer's Choice: ")
        self.result_message.set("Let's Play!")

        # Labels
        tk.Label(master, text="Rock Paper Scissors Game", font=('Arial', 16, 'bold')).pack(pady=10)
        tk.Label(master, textvariable=self.user_choice, font=('Arial', 12)).pack()
        tk.Label(master, textvariable=self.computer_choice, font=('Arial', 12)).pack()
        tk.Label(master, textvariable=self.result_message, font=('Arial', 14, 'italic'), fg='blue').pack(pady=10)

        # Buttons for choices
        button_frame = tk.Frame(master)
        button_frame.pack(pady=10)

        tk.Button(button_frame, text="Rock", width=10, command=lambda: self.play_game("rock")).pack(side=tk.LEFT, padx=5)
        tk.Button(button_frame, text="Paper", width=10, command=lambda: self.play_game("paper")).pack(side=tk.LEFT, padx=5)
        tk.Button(button_frame, text="Scissors", width=10, command=lambda: self.play_game("scissors")).pack(side=tk.LEFT, padx=5)

        # Play again button
        tk.Button(master, text="Play Again", command=self.reset_game).pack(pady=5)

    def play_game(self, user_selection):
        choices = ["rock", "paper", "scissors"]
        computer_selection = random.choice(choices)

        self.user_choice.set(f"Your Choice: {user_selection.capitalize()}")
        self.computer_choice.set(f"Computer's Choice: {computer_selection.capitalize()}")

        result = self.determine_winner(user_selection, computer_selection)
        self.result_message.set(result)

    def determine_winner(self, user, computer):
        if user == computer:
            return "It's a Tie!"
        elif (
            (user == "rock" and computer == "scissors") or
            (user == "paper" and computer == "rock") or
            (user == "scissors" and computer == "paper")
        ):
            return "You Win!"
        else:
            return "Computer Wins!"

    def reset_game(self):
        self.user_choice.set("Your Choice: ")
        self.computer_choice.set("Computer's Choice: ")
        self.result_message.set("Let's Play!")

root = tk.Tk()
game = RockPaperScissors(root)
root.mainloop()