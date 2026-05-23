# Guess a Number Game using OOP Concepts

import random
import time
from abc import ABC, abstractmethod
from enum import Enum
from datetime import datetime

class Color:
    """ANSI color codes"""
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    END = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'


class Difficulty(Enum):
    """Game difficulty levels"""
    EASY = ('Easy', 1, 50, 15)
    MEDIUM = ('Medium', 1, 100, 10)
    HARD = ('Hard', 1, 1000, 7)
    EXPERT = ('Expert', 1, 10000, 5)
    
    def __init__(self, name, min_val, max_val, attempts):
        self.display_name = name
        self.min_value = min_val
        self.max_value = max_val
        self.max_attempts = attempts


class GameMode(Enum):
    """Different game modes"""
    SINGLE_PLAYER = "Single Player"
    MULTIPLAYER = "Multiplayer"
    AI_MODE = "AI vs Player"


class Player:
    """Represents a player"""
    
    def __init__(self, name, is_ai=False):
        self.name = name
        self.is_ai = is_ai
        self.score = 0
        self.games_played = 0
        self.games_won = 0
        self.total_guesses = 0
        self.average_guesses = 0
    
    def add_win(self, guesses):
        """Add a win to player stats"""
        self.games_won += 1
        self.games_played += 1
        self.total_guesses += guesses
        self.average_guesses = self.total_guesses / self.games_played
        self.score += (100 - guesses * 5)  # Score based on guesses
    
    def add_loss(self):
        """Add a loss to player stats"""
        self.games_played += 1
    
    def display_stats(self):
        """Display player statistics"""
        win_rate = (self.games_won / self.games_played * 100) if self.games_played > 0 else 0
        
        stats = f"""
{Color.BOLD}{Color.CYAN}
╔════════════════════════════════════════════════════════════════╗
║              PLAYER STATISTICS - {self.name}
╠════════════════════════════════════════════════════════════════╣
║  Games Played:           {self.games_played:<39} ║
║  Games Won:              {self.games_won:<39} ║
║  Win Rate:               {win_rate:.1f}%{' '*(40-len(f'{win_rate:.1f}%'))} ║
║  Total Guesses:          {self.total_guesses:<39} ║
║  Average Guesses:        {self.average_guesses:.2f}{' '*(36-len(f'{self.average_guesses:.2f}'))} ║
║  Total Score:            {self.score:<39} ║
╚════════════════════════════════════════════════════════════════╝
{Color.END}
        """
        return stats
    
    def __str__(self):
        return f"{self.name} (AI)" if self.is_ai else self.name


class Game(ABC):
    """Abstract base class for game"""
    
    def __init__(self, difficulty):
        self.difficulty = difficulty
        self.secret_number = None
        self.guess_count = 0
        self.start_time = None
        self.end_time = None
        self.guesses_made = []
        self.is_game_over = False
    
    @abstractmethod
    def generate_number(self):
        """Generate secret number"""
        pass
    
    @abstractmethod
    def make_guess(self, guess):
        """Process a guess"""
        pass
    
    @abstractmethod
    def display_result(self):
        """Display game result"""
        pass
    
    def get_time_elapsed(self):
        """Get elapsed time"""
        if self.start_time and self.end_time:
            return (self.end_time - self.start_time).total_seconds()
        return 0
    
    def get_feedback(self, guess, secret):
        """Get feedback for a guess"""
        if guess == secret:
            return "Correct", "Exact match!"
        elif guess < secret:
            return "Too Low", "Try a higher number"
        else:
            return "Too High", "Try a lower number"


class SinglePlayerGame(Game):
    """Single player game mode"""
    
    def __init__(self, player, difficulty):
        super().__init__(difficulty)
        self.player = player
        self.generate_number()
        self.start_time = datetime.now()
    
    def generate_number(self):
        """Generate secret number"""
        self.secret_number = random.randint(
            self.difficulty.min_value,
            self.difficulty.max_value
        )
    
    def make_guess(self, guess):
        """Process a guess"""
        if self.is_game_over:
            return False, "Game is already over!"
        
        try:
            guess = int(guess)
            
            # Validate range
            if guess < self.difficulty.min_value or guess > self.difficulty.max_value:
                return False, f"Please enter a number between {self.difficulty.min_value} and {self.difficulty.max_value}"
            
            # Check if already guessed
            if guess in self.guesses_made:
                return False, "You already guessed this number!"
            
            self.guesses_made.append(guess)
            self.guess_count += 1
            
            if self.guess_count > self.difficulty.max_attempts:
                self.is_game_over = True
                self.end_time = datetime.now()
                return False, f"Out of attempts! The number was {self.secret_number}"
            
            status, message = self.get_feedback(guess, self.secret_number)
            
            if status == "Correct":
                self.is_game_over = True
                self.end_time = datetime.now()
                self.player.add_win(self.guess_count)
                return True, message
            else:
                remaining = self.difficulty.max_attempts - self.guess_count
                return True, f"{message} | Attempts remaining: {remaining}"
        
        except ValueError:
            return False, "Invalid input! Please enter a valid number."
    
    def display_result(self):
        """Display game result"""
        time_taken = self.get_time_elapsed()
        result = f"""
{Color.BOLD}{Color.GREEN}
╔════════════════════════════════════════════════════════════════╗
║                    GAME RESULT                                 ║
╠════════════════════════════════════════════════════════════════╣
║
║  Player: {self.player.name:<53} ║
║  Difficulty: {self.difficulty.display_name:<49} ║
║  Secret Number: {self.secret_number:<46} ║
║  Total Guesses: {self.guess_count:<47} ║
║  Time Taken: {time_taken:.2f} seconds{' '*(39-len(f'{time_taken:.2f}'))} ║
║  Guesses Made: {str(self.guesses_made):<48} ║
║
║  Status: {('✓ WON!' if self.is_game_over and self.guess_count <= self.difficulty.max_attempts else '✗ LOST!'):<53} ║
║
╚════════════════════════════════════════════════════════════════╝
{Color.END}
        """
        return result


class MultiplayerGame(Game):
    """Multiplayer game mode"""
    
    def __init__(self, player1, player2, difficulty):
        super().__init__(difficulty)
        self.player1 = player1
        self.player2 = player2
        self.current_player = player1
        self.other_player = player2
        self.generate_number()
        self.start_time = datetime.now()
    
    def generate_number(self):
        """Generate secret number"""
        self.secret_number = random.randint(
            self.difficulty.min_value,
            self.difficulty.max_value
        )
    
    def switch_player(self):
        """Switch to other player"""
        self.current_player, self.other_player = self.other_player, self.current_player
    
    def make_guess(self, guess):
        """Process a guess"""
        if self.is_game_over:
            return False, "Game is already over!"
        
        try:
            guess = int(guess)
            
            # Validate range
            if guess < self.difficulty.min_value or guess > self.difficulty.max_value:
                return False, f"Please enter a number between {self.difficulty.min_value} and {self.difficulty.max_value}"
            
            # Check if already guessed
            if guess in self.guesses_made:
                return False, "This number was already guessed!"
            
            self.guesses_made.append(guess)
            self.guess_count += 1
            
            if self.guess_count > self.difficulty.max_attempts:
                self.is_game_over = True
                self.end_time = datetime.now()
                self.other_player.add_win(0)
                self.current_player.add_loss()
                return False, f"Out of attempts! {self.other_player.name} wins! The number was {self.secret_number}"
            
            status, message = self.get_feedback(guess, self.secret_number)
            
            if status == "Correct":
                self.is_game_over = True
                self.end_time = datetime.now()
                self.current_player.add_win(self.guess_count)
                self.other_player.add_loss()
                return True, f"{self.current_player.name} WINS! {message}"
            else:
                remaining = self.difficulty.max_attempts - self.guess_count
                return True, f"{self.current_player.name}'s guess: {guess} | {message} | Attempts remaining: {remaining}"
        
        except ValueError:
            return False, "Invalid input! Please enter a valid number."
    
    def display_result(self):
        """Display game result"""
        time_taken = self.get_time_elapsed()
        winner = self.current_player if self.is_game_over else None
        
        result = f"""
{Color.BOLD}{Color.YELLOW}
╔════════════════════════════════════════════════════════════════╗
║              MULTIPLAYER GAME RESULT                           ║
╠════════════════════════════════════════════════════════════════╣
║
║  Player 1: {self.player1.name:<48} ║
║  Player 2: {self.player2.name:<48} ║
║  Difficulty: {self.difficulty.display_name:<45} ║
║  Secret Number: {self.secret_number:<42} ║
║  Total Guesses: {self.guess_count:<43} ║
║  Time Taken: {time_taken:.2f} seconds{' '*(35-len(f'{time_taken:.2f}'))} ║
║  Guesses Made: {str(self.guesses_made):<44} ║
║
║  Winner: {(winner.name if winner else 'Draw'):<51} ║
║
╚════════════════════════════════════════════════════════════════╝
{Color.END}
        """
        return result


class AIGame(Game):
    """AI vs Player game mode"""
    
    def __init__(self, player, difficulty):
        super().__init__(difficulty)
        self.player = player
        self.ai_player = Player("AI", is_ai=True)
        self.min_range = difficulty.min_value
        self.max_range = difficulty.max_value
        self.generate_number()
        self.start_time = datetime.now()
    
    def generate_number(self):
        """Generate secret number"""
        self.secret_number = random.randint(
            self.difficulty.min_value,
            self.difficulty.max_value
        )
    
    def ai_guess(self):
        """AI makes a guess using binary search"""
        ai_guess = (self.min_range + self.max_range) // 2
        
        if ai_guess < self.secret_number:
            self.min_range = ai_guess + 1
        elif ai_guess > self.secret_number:
            self.max_range = ai_guess - 1
        
        return ai_guess
    
    def make_guess(self, guess):
        """Process a guess"""
        if self.is_game_over:
            return False, "Game is already over!"
        
        try:
            guess = int(guess)
            
            # Validate range
            if guess < self.difficulty.min_value or guess > self.difficulty.max_value:
                return False, f"Please enter a number between {self.difficulty.min_value} and {self.difficulty.max_value}"
            
            # Check if already guessed
            if guess in self.guesses_made:
                return False, "You already guessed this number!"
            
            self.guesses_made.append(guess)
            self.guess_count += 1
            
            # AI makes a guess
            ai_guess = self.ai_guess()
            
            player_status, player_msg = self.get_feedback(guess, self.secret_number)
            ai_status, ai_msg = self.get_feedback(ai_guess, self.secret_number)
            
            feedback = f"""
Player guess: {guess} → {player_msg}
AI guess: {ai_guess} → {ai_msg}
            """
            
            if ai_status == "Correct":
                self.is_game_over = True
                self.end_time = datetime.now()
                self.ai_player.add_win(self.guess_count)
                self.player.add_loss()
                return False, f"AI wins! The number was {self.secret_number}\n{feedback}"
            
            if player_status == "Correct":
                self.is_game_over = True
                self.end_time = datetime.now()
                self.player.add_win(self.guess_count)
                self.ai_player.add_loss()
                return True, f"You win! You found {self.secret_number} before AI!\n{feedback}"
            
            if self.guess_count >= self.difficulty.max_attempts:
                self.is_game_over = True
                self.end_time = datetime.now()
                self.ai_player.add_win(0)
                self.player.add_loss()
                return False, f"Out of attempts! AI wins! The number was {self.secret_number}\n{feedback}"
            
            remaining = self.difficulty.max_attempts - self.guess_count
            return True, f"{feedback}Attempts remaining: {remaining}"
        
        except ValueError:
            return False, "Invalid input! Please enter a valid number."
    
    def display_result(self):
        """Display game result"""
        time_taken = self.get_time_elapsed()
        result = f"""
{Color.BOLD}{Color.CYAN}
╔════════════════════════════════════════════════════════════════╗
║              AI vs PLAYER GAME RESULT                          ║
╠════════════════════════════════════════════════════════════════╣
║
║  Player: {self.player.name:<52} ║
║  AI: AI System                                                 ║
║  Difficulty: {self.difficulty.display_name:<45} ║
║  Secret Number: {self.secret_number:<42} ║
║  Total Guesses: {self.guess_count:<43} ║
║  Time Taken: {time_taken:.2f} seconds{' '*(35-len(f'{time_taken:.2f}'))} ║
║
║  Winner: {('✓ Player' if self.is_game_over and self.guess_count <= self.difficulty.max_attempts else '✗ AI'):<50} ║
║
╚════════════════════════════════════════════════════════════════╝
{Color.END}
        """
        return result


class GameLeaderboard:
    """Manages game leaderboard"""
    
    def __init__(self):
        self.players = {}
    
    def add_player(self, player):
        """Add player to leaderboard"""
        if player.name not in self.players:
            self.players[player.name] = player
    
    def display_leaderboard(self):
        """Display leaderboard sorted by score"""
        if not self.players:
            return f"{Color.YELLOW}No players in leaderboard!{Color.END}"
        
        sorted_players = sorted(self.players.values(), key=lambda p: p.score, reverse=True)
        
        display = f"""
{Color.BOLD}{Color.CYAN}
╔════════════════════════════════════════════════════════════════╗
║                     LEADERBOARD                                ║
╠════════════════════════════════════════════════════════════════╣
║  Rank  Player Name       Score    Games    Wins    Win Rate   ║
╠════════════════════════════════════════════════════════════════╣
"""
        
        for rank, player in enumerate(sorted_players, 1):
            win_rate = (player.games_won / player.games_played * 100) if player.games_played > 0 else 0
            display += f"║  {rank:<4} {player.name:<15} {player.score:<8} {player.games_played:<8} {player.games_won:<7} {win_rate:.1f}%{' '*(11-len(f'{win_rate:.1f}%'))} ║\n"
        
        display += f"""╚════════════════════════════════════════════════════════════════╝
{Color.END}
        """
        return display


# ============= MAIN MENU INTERFACE =============

def display_main_menu():
    """Display main menu"""
    print(f"""
{Color.BOLD}{Color.CYAN}
╔════════════════════════════════════════════════════════════════╗
║                                                                ║
║              GUESS THE NUMBER GAME                             ║
║                   OOP Implementation                           ║
║                                                                ║
║  1. Single Player Game                                         ║
║  2. Multiplayer Game (2 Players)                               ║
║  3. AI vs Player                                               ║
║  4. View Player Statistics                                     ║
║  5. View Leaderboard                                           ║
║  6. Game Rules                                                 ║
║  7. Exit                                                       ║
║                                                                ║
╚════════════════════════════════════════════════════════════════╝
{Color.END}
    """)


def display_difficulty_menu():
    """Display difficulty selection menu"""
    print(f"""
{Color.BOLD}{Color.YELLOW}
╔════════════════════════════════════════════════════════════════╗
║                  SELECT DIFFICULTY                             ║
╠════════════════════════════════════════════════════════════════╣
║
║  1. Easy (1-50, 15 attempts)                                   ║
║  2. Medium (1-100, 10 attempts)                                ║
║  3. Hard (1-1000, 7 attempts)                                  ║
║  4. Expert (1-10000, 5 attempts)                               ║
║
╚════════════════════════════════════════════════════════════════╝
{Color.END}
    """)


def show_rules():
    """Display game rules"""
    rules = f"""
{Color.BOLD}{Color.GREEN}
╔════════════════════════════════════════════════════════════════╗
║                      GAME RULES                                ║
╠════════════════════════════════════════════════════════════════╣
║
║  1. A secret number is generated based on difficulty level    ║
║  2. You have limited attempts to guess the number             ║
║  3. After each guess, you receive feedback:                   ║
║     - "Correct" if you guessed the right number               ║
║     - "Too High" if your guess is too high                    ║
║     - "Too Low" if your guess is too low                      ║
║  4. Try to guess the number with minimum attempts             ║
║  5. Your score depends on number of attempts                  ║
║
║  GAME MODES:                                                   ║
║  • Single Player: Play alone against the game                 ║
║  • Multiplayer: Two players take turns guessing               ║
║  • AI Mode: Race against AI to find the number                ║
║
║  DIFFICULTY LEVELS:                                            ║
║  • Easy: Number range 1-50, 15 attempts allowed               ║
║  • Medium: Number range 1-100, 10 attempts allowed            ║
║  • Hard: Number range 1-1000, 7 attempts allowed              ║
║  • Expert: Number range 1-10000, 5 attempts allowed           ║
║
║  SCORING:                                                      ║
║  • Score = 100 - (Number of Guesses × 5)                      ║
║  • Higher score = fewer guesses needed                        ║
║
╚════════════════════════════════════════════════════════════════╝
{Color.END}
    """
    return rules


# ============= MAIN PROGRAM =============

def main():
    """Main program"""
    
    leaderboard = GameLeaderboard()
    current_game = None
    player1 = None
    player2 = None
    
    print(f"""
{Color.BOLD}{Color.HEADER}
╔════════════════════════════════════════════════════════════════╗
║                                                                ║
║          WELCOME TO GUESS THE NUMBER GAME!                     ║
║                   Let's Have Fun! 🎮                          ║
║                                                                ║
╚════════════════════════════════════════════════════════════════╝
{Color.END}
    """)
    
    while True:
        display_main_menu()
        
        try:
            choice = input(f"{Color.BLUE}Enter your choice (1-7): {Color.END}").strip()
            
            if choice == '1':
                # Single Player Game
                player_name = input(f"\n{Color.GREEN}Enter your name: {Color.END}").strip()
                
                if not player_name:
                    player_name = "Player"
                
                player = Player(player_name)
                leaderboard.add_player(player)
                
                display_difficulty_menu()
                difficulty_choice = input(f"{Color.BLUE}Select difficulty (1-4): {Color.END}").strip()
                
                difficulty_map = {
                    '1': Difficulty.EASY,
                    '2': Difficulty.MEDIUM,
                    '3': Difficulty.HARD,
                    '4': Difficulty.EXPERT
                }
                
                if difficulty_choice not in difficulty_map:
                    print(f"{Color.RED}✗ Invalid choice!{Color.END}")
                    continue
                
                difficulty = difficulty_map[difficulty_choice]
                
                print(f"\n{Color.CYAN}🎯 Starting {difficulty.display_name} game...{Color.END}\n")
                time.sleep(1)
                
                current_game = SinglePlayerGame(player, difficulty)
                
                print(f"{Color.YELLOW}Think of a number between {difficulty.min_value} and {difficulty.max_value}!{Color.END}")
                print(f"You have {difficulty.max_attempts} attempts.\n")
                
                while not current_game.is_game_over:
                    try:
                        guess = input(f"{Color.GREEN}Guess #{current_game.guess_count + 1}: {Color.END}").strip()
                        
                        success, message = current_game.make_guess(guess)
                        
                        if success:
                            if current_game.is_game_over:
                                print(f"{Color.GREEN}✓ {message}{Color.END}\n")
                            else:
                                print(f"{Color.CYAN}→ {message}{Color.END}\n")
                        else:
                            print(f"{Color.RED}✗ {message}{Color.END}\n")
                    
                    except KeyboardInterrupt:
                        print(f"\n{Color.YELLOW}Game interrupted!{Color.END}")
                        current_game.is_game_over = True
                        break
                
                print(current_game.display_result())
            
            elif choice == '2':
                # Multiplayer Game
                player1_name = input(f"\n{Color.GREEN}Enter Player 1 name: {Color.END}").strip()
                if not player1_name:
                    player1_name = "Player 1"
                
                player2_name = input(f"{Color.GREEN}Enter Player 2 name: {Color.END}").strip()
                if not player2_name:
                    player2_name = "Player 2"
                
                player1 = Player(player1_name)
                player2 = Player(player2_name)
                
                leaderboard.add_player(player1)
                leaderboard.add_player(player2)
                
                display_difficulty_menu()
                difficulty_choice = input(f"{Color.BLUE}Select difficulty (1-4): {Color.END}").strip()
                
                difficulty_map = {
                    '1': Difficulty.EASY,
                    '2': Difficulty.MEDIUM,
                    '3': Difficulty.HARD,
                    '4': Difficulty.EXPERT
                }
                
                if difficulty_choice not in difficulty_map:
                    print(f"{Color.RED}✗ Invalid choice!{Color.END}")
                    continue
                
                difficulty = difficulty_map[difficulty_choice]
                
                print(f"\n{Color.CYAN}🎯 Starting {difficulty.display_name} multiplayer game...{Color.END}\n")
                time.sleep(1)
                
                current_game = MultiplayerGame(player1, player2, difficulty)
                
                print(f"{Color.YELLOW}A secret number has been generated between {difficulty.min_value} and {difficulty.max_value}!{Color.END}")
                print(f"You have {difficulty.max_attempts} attempts total.\n")
                
                while not current_game.is_game_over:
                    try:
                        guess = input(f"{Color.GREEN}{current_game.current_player.name}'s guess #{current_game.guess_count + 1}: {Color.END}").strip()
                        
                        success, message = current_game.make_guess(guess)
                        
                        if success:
                            if current_game.is_game_over:
                                print(f"{Color.GREEN}✓ {message}{Color.END}\n")
                            else:
                                print(f"{Color.CYAN}→ {message}{Color.END}\n")
                        else:
                            print(f"{Color.RED}✗ {message}{Color.END}\n")
                        
                        if not current_game.is_game_over:
                            current_game.switch_player()
                            input(f"{Color.YELLOW}Press Enter to continue to {current_game.current_player.name}'s turn...{Color.END}")
                            print()
                    
                    except KeyboardInterrupt:
                        print(f"\n{Color.YELLOW}Game interrupted!{Color.END}")
                        current_game.is_game_over = True
                        break
                
                print(current_game.display_result())
            
            elif choice == '3':
                # AI vs Player Game
                player_name = input(f"\n{Color.GREEN}Enter your name: {Color.END}").strip()
                
                if not player_name:
                    player_name = "Player"
                
                player = Player(player_name)
                leaderboard.add_player(player)
                
                display_difficulty_menu()
                difficulty_choice = input(f"{Color.BLUE}Select difficulty (1-4): {Color.END}").strip()
                
                difficulty_map = {
                    '1': Difficulty.EASY,
                    '2': Difficulty.MEDIUM,
                    '3': Difficulty.HARD,
                    '4': Difficulty.EXPERT
                }
                
                if difficulty_choice not in difficulty_map:
                    print(f"{Color.RED}✗ Invalid choice!{Color.END}")
                    continue
                
                difficulty = difficulty_map[difficulty_choice]
                
                print(f"\n{Color.CYAN}🤖 Starting AI vs Player game...{Color.END}\n")
                time.sleep(1)
                
                current_game = AIGame(player, difficulty)
                
                print(f"{Color.YELLOW}AI and you are racing to find the number between {difficulty.min_value} and {difficulty.max_value}!{Color.END}")
                print(f"You have {difficulty.max_attempts} attempts.\n")
                
                while not current_game.is_game_over:
                    try:
                        guess = input(f"{Color.GREEN}Your guess #{current_game.guess_count + 1}: {Color.END}").strip()
                        
                        success, message = current_game.make_guess(guess)
                        
                        print(f"\n{Color.CYAN}{message}{Color.END}\n")
                    
                    except KeyboardInterrupt:
                        print(f"\n{Color.YELLOW}Game interrupted!{Color.END}")
                        current_game.is_game_over = True
                        break
                
                print(current_game.display_result())
            
            elif choice == '4':
                # View player statistics
                if not leaderboard.players:
                    print(f"\n{Color.YELLOW}No players yet!{Color.END}\n")
                    continue
                
                print(f"{Color.CYAN}Select a player to view stats:{Color.END}")
                
                players_list = list(leaderboard.players.values())
                
                for i, player in enumerate(players_list, 1):
                    print(f"{i}. {player.name} (Games: {player.games_played})")
                
                try:
                    choice_idx = int(input(f"{Color.GREEN}Enter player number: {Color.END}").strip()) - 1
                    
                    if 0 <= choice_idx < len(players_list):
                        print(players_list[choice_idx].display_stats())
                    else:
                        print(f"{Color.RED}✗ Invalid choice!{Color.END}")
                
                except ValueError:
                    print(f"{Color.RED}✗ Invalid input!{Color.END}")
            
            elif choice == '5':
                # View leaderboard
                print(leaderboard.display_leaderboard())
            
            elif choice == '6':
                # Show rules
                print(show_rules())
            
            elif choice == '7':
                # Exit
                print(f"\n{Color.BOLD}{Color.GREEN}")
                print("╔════════════════════════════════════════════════════════════════╗")
                print("║    Thank you for playing Guess the Number Game!               ║")
                print("║    See you next time! 👋                                       ║")
                print("╚════════════════════════════════════════════════════════════════╝")
                print(f"{Color.END}\n")
                break
            
            else:
                print(f"\n{Color.RED}✗ Invalid choice!{Color.END}\n")
        
        except KeyboardInterrupt:
            print(f"\n\n{Color.YELLOW}Program interrupted!{Color.END}\n")
            break
        except Exception as e:
            print(f"\n{Color.RED}✗ Error: {str(e)}{Color.END}\n")


# Run the program
if __name__ == "__main__":
    main()