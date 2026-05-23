# Rock Paper Scissors Game using Tkinter GUI

import tkinter as tk
from tkinter import messagebox
import random
from enum import Enum

class Choice(Enum):
    """Enum for game choices"""
    ROCK = "Rock"
    PAPER = "Paper"
    SCISSORS = "Scissors"


class RockPaperScissorsGame:
    """Main game class"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Rock Paper Scissors Game")
        self.root.geometry("800x600")
        self.root.configure(bg="#2c3e50")
        
        # Game variables
        self.player_score = 0
        self.computer_score = 0
        self.rounds_played = 0
        self.player_choice = None
        self.computer_choice = None
        self.result_message = ""
        
        # Create GUI
        self.create_widgets()
    
    def create_widgets(self):
        """Create all GUI widgets"""
        
        # Title
        title_frame = tk.Frame(self.root, bg="#34495e", height=80)
        title_frame.pack(fill=tk.X, padx=0, pady=0)
        
        title_label = tk.Label(
            title_frame,
            text="🎮 ROCK PAPER SCISSORS 🎮",
            font=("Arial", 28, "bold"),
            bg="#34495e",
            fg="#ecf0f1"
        )
        title_label.pack(pady=20)
        
        # Score frame
        score_frame = tk.Frame(self.root, bg="#2c3e50")
        score_frame.pack(fill=tk.X, padx=20, pady=10)
        
        # Player score
        player_score_label = tk.Label(
            score_frame,
            text="Player Score:",
            font=("Arial", 14, "bold"),
            bg="#2c3e50",
            fg="#3498db"
        )
        player_score_label.pack(side=tk.LEFT, padx=10)
        
        self.player_score_value = tk.Label(
            score_frame,
            text="0",
            font=("Arial", 16, "bold"),
            bg="#2c3e50",
            fg="#2ecc71"
        )
        self.player_score_value.pack(side=tk.LEFT, padx=5)
        
        # Separator
        separator1 = tk.Label(
            score_frame,
            text="|",
            font=("Arial", 16),
            bg="#2c3e50",
            fg="#ecf0f1"
        )
        separator1.pack(side=tk.LEFT, padx=20)
        
        # Computer score
        computer_score_label = tk.Label(
            score_frame,
            text="Computer Score:",
            font=("Arial", 14, "bold"),
            bg="#2c3e50",
            fg="#e74c3c"
        )
        computer_score_label.pack(side=tk.LEFT, padx=10)
        
        self.computer_score_value = tk.Label(
            score_frame,
            text="0",
            font=("Arial", 16, "bold"),
            bg="#2c3e50",
            fg="#2ecc71"
        )
        self.computer_score_value.pack(side=tk.LEFT, padx=5)
        
        # Rounds played
        separator2 = tk.Label(
            score_frame,
            text="|",
            font=("Arial", 16),
            bg="#2c3e50",
            fg="#ecf0f1"
        )
        separator2.pack(side=tk.LEFT, padx=20)
        
        rounds_label = tk.Label(
            score_frame,
            text="Rounds:",
            font=("Arial", 14, "bold"),
            bg="#2c3e50",
            fg="#f39c12"
        )
        rounds_label.pack(side=tk.LEFT, padx=10)
        
        self.rounds_value = tk.Label(
            score_frame,
            text="0",
            font=("Arial", 16, "bold"),
            bg="#2c3e50",
            fg="#2ecc71"
        )
        self.rounds_value.pack(side=tk.LEFT, padx=5)
        
        # Choices frame
        choices_frame = tk.Frame(self.root, bg="#2c3e50")
        choices_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Instructions
        instructions_label = tk.Label(
            choices_frame,
            text="Choose your move:",
            font=("Arial", 14, "bold"),
            bg="#2c3e50",
            fg="#ecf0f1"
        )
        instructions_label.pack(pady=10)
        
        # Buttons frame
        buttons_frame = tk.Frame(choices_frame, bg="#2c3e50")
        buttons_frame.pack(pady=20)
        
        # Rock button
        self.rock_btn = tk.Button(
            buttons_frame,
            text="✊ ROCK",
            font=("Arial", 16, "bold"),
            bg="#3498db",
            fg="white",
            width=12,
            height=3,
            command=lambda: self.play_game(Choice.ROCK),
            relief=tk.RAISED,
            bd=3,
            activebackground="#2980b9"
        )
        self.rock_btn.pack(side=tk.LEFT, padx=10)
        
        # Paper button
        self.paper_btn = tk.Button(
            buttons_frame,
            text="✋ PAPER",
            font=("Arial", 16, "bold"),
            bg="#2ecc71",
            fg="white",
            width=12,
            height=3,
            command=lambda: self.play_game(Choice.PAPER),
            relief=tk.RAISED,
            bd=3,
            activebackground="#27ae60"
        )
        self.paper_btn.pack(side=tk.LEFT, padx=10)
        
        # Scissors button
        self.scissors_btn = tk.Button(
            buttons_frame,
            text="✌ SCISSORS",
            font=("Arial", 16, "bold"),
            bg="#e74c3c",
            fg="white",
            width=12,
            height=3,
            command=lambda: self.play_game(Choice.SCISSORS),
            relief=tk.RAISED,
            bd=3,
            activebackground="#c0392b"
        )
        self.scissors_btn.pack(side=tk.LEFT, padx=10)
        
        # Result frame
        result_frame = tk.Frame(self.root, bg="#34495e")
        result_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Result label
        self.result_label = tk.Label(
            result_frame,
            text="Make your choice to start!",
            font=("Arial", 16, "bold"),
            bg="#34495e",
            fg="#ecf0f1",
            wraplength=700
        )
        self.result_label.pack(pady=20)
        
        # Choices display frame
        display_frame = tk.Frame(result_frame, bg="#34495e")
        display_frame.pack(fill=tk.BOTH, expand=True)
        
        # Player choice display
        player_choice_label = tk.Label(
            display_frame,
            text="Your Choice:",
            font=("Arial", 12, "bold"),
            bg="#34495e",
            fg="#3498db"
        )
        player_choice_label.pack(side=tk.LEFT, padx=20)
        
        self.player_choice_display = tk.Label(
            display_frame,
            text="---",
            font=("Arial", 14, "bold"),
            bg="#34495e",
            fg="#2ecc71"
        )
        self.player_choice_display.pack(side=tk.LEFT, padx=10)
        
        # Vs label
        vs_label = tk.Label(
            display_frame,
            text="vs",
            font=("Arial", 12, "bold"),
            bg="#34495e",
            fg="#ecf0f1"
        )
        vs_label.pack(side=tk.LEFT, padx=20)
        
        # Computer choice display
        computer_choice_label = tk.Label(
            display_frame,
            text="Computer:",
            font=("Arial", 12, "bold"),
            bg="#34495e",
            fg="#e74c3c"
        )
        computer_choice_label.pack(side=tk.LEFT, padx=20)
        
        self.computer_choice_display = tk.Label(
            display_frame,
            text="---",
            font=("Arial", 14, "bold"),
            bg="#34495e",
            fg="#f39c12"
        )
        self.computer_choice_display.pack(side=tk.LEFT, padx=10)
        
        # Control buttons frame
        control_frame = tk.Frame(self.root, bg="#2c3e50")
        control_frame.pack(fill=tk.X, padx=20, pady=10)
        
        # Reset button
        self.reset_btn = tk.Button(
            control_frame,
            text="🔄 New Game",
            font=("Arial", 12, "bold"),
            bg="#f39c12",
            fg="white",
            width=15,
            command=self.reset_game,
            relief=tk.RAISED,
            bd=2,
            activebackground="#e67e22"
        )
        self.reset_btn.pack(side=tk.LEFT, padx=5)
        
        # Exit button
        self.exit_btn = tk.Button(
            control_frame,
            text="❌ Exit",
            font=("Arial", 12, "bold"),
            bg="#7f8c8d",
            fg="white",
            width=15,
            command=self.root.quit,
            relief=tk.RAISED,
            bd=2,
            activebackground="#95a5a6"
        )
        self.exit_btn.pack(side=tk.LEFT, padx=5)
        
        # Statistics button
        self.stats_btn = tk.Button(
            control_frame,
            text="📊 Statistics",
            font=("Arial", 12, "bold"),
            bg="#9b59b6",
            fg="white",
            width=15,
            command=self.show_statistics,
            relief=tk.RAISED,
            bd=2,
            activebackground="#8e44ad"
        )
        self.stats_btn.pack(side=tk.LEFT, padx=5)
    
    def get_computer_choice(self):
        """Get random choice for computer"""
        choices = [Choice.ROCK, Choice.PAPER, Choice.SCISSORS]
        return random.choice(choices)
    
    def determine_winner(self, player_choice, computer_choice):
        """
        Determine winner of the game
        
        Rules:
        - Rock beats Scissors
        - Scissors beats Paper
        - Paper beats Rock
        """
        if player_choice == computer_choice:
            return "TIE"
        
        # Define winning conditions
        winning_conditions = {
            Choice.ROCK: Choice.SCISSORS,
            Choice.SCISSORS: Choice.PAPER,
            Choice.PAPER: Choice.ROCK
        }
        
        if winning_conditions[player_choice] == computer_choice:
            return "WIN"
        else:
            return "LOSE"
    
    def play_game(self, player_choice):
        """Play a round of the game"""
        
        # Get computer choice
        self.computer_choice = self.get_computer_choice()
        self.player_choice = player_choice
        
        # Update displays
        self.player_choice_display.config(text=player_choice.value)
        self.computer_choice_display.config(text=self.computer_choice.value)
        
        # Determine winner
        result = self.determine_winner(player_choice, self.computer_choice)
        
        # Update scores and rounds
        self.rounds_played += 1
        self.rounds_value.config(text=str(self.rounds_played))
        
        # Generate result message
        if result == "WIN":
            self.player_score += 1
            self.result_message = f"🎉 You Win! {player_choice.value} beats {self.computer_choice.value}!"
            self.result_label.config(fg="#2ecc71")
        elif result == "LOSE":
            self.computer_score += 1
            self.result_message = f"😔 You Lose! {self.computer_choice.value} beats {player_choice.value}!"
            self.result_label.config(fg="#e74c3c")
        else:  # TIE
            self.result_message = f"🤝 It's a Tie! Both chose {player_choice.value}!"
            self.result_label.config(fg="#f39c12")
        
        # Update result label
        self.result_label.config(text=self.result_message)
        
        # Update score labels
        self.player_score_value.config(text=str(self.player_score))
        self.computer_score_value.config(text=str(self.computer_score))
    
    def reset_game(self):
        """Reset the game"""
        self.player_score = 0
        self.computer_score = 0
        self.rounds_played = 0
        self.player_choice = None
        self.computer_choice = None
        
        # Update displays
        self.player_score_value.config(text="0")
        self.computer_score_value.config(text="0")
        self.rounds_value.config(text="0")
        self.result_label.config(text="Game Reset! Make your choice to start!")
        self.result_label.config(fg="#ecf0f1")
        self.player_choice_display.config(text="---")
        self.computer_choice_display.config(text="---")
        
        messagebox.showinfo("Game Reset", "The game has been reset!\nNew game started.")
    
    def show_statistics(self):
        """Show game statistics"""
        
        if self.rounds_played == 0:
            messagebox.showinfo("Statistics", "No games played yet!")
            return
        
        # Calculate statistics
        win_percentage = (self.player_score / self.rounds_played) * 100
        lose_percentage = (self.computer_score / self.rounds_played) * 100
        
        # Determine winner
        if self.player_score > self.computer_score:
            overall_result = "🏆 You are winning!"
        elif self.computer_score > self.player_score:
            overall_result = "💻 Computer is winning!"
        else:
            overall_result = "🤝 It's tied!"
        
        stats_message = f"""
╔════════════════════════════════════════╗
║         GAME STATISTICS                 ║
╠════════════════════════════════════════╣
║ Total Rounds Played: {self.rounds_played:<17} ║
║ Your Wins:          {self.player_score:<17} ║
║ Computer Wins:      {self.computer_score:<17} ║
║ Win Rate (You):     {win_percentage:.1f}%{' '*(20-len(f'{win_percentage:.1f}%'))}║
║ Win Rate (Computer):{lose_percentage:.1f}%{' '*(19-len(f'{lose_percentage:.1f}%'))}║
║                                        ║
║ {overall_result:<36} ║
╚════════════════════════════════════════╝
        """
        
        messagebox.showinfo("Game Statistics", stats_message)
    
    def run(self):
        """Run the game"""
        self.root.mainloop()


# Create and run the game
if __name__ == "__main__":
    root = tk.Tk()
    game = RockPaperScissorsGame(root)
    game.run()