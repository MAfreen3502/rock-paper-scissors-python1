import random
from datetime import datetime

CHOICES = {"r": "rock", "p": "paper", "s": "scissors"}
RESULT_FILE = "game_history.txt"

def get_computer_choice():
    return random.choice(list(CHOICES.values()))


def get_user_choice():
    while True:
        choice = input("Enter rock (r), paper (p), scissors (s): ").lower().strip()
        if choice in CHOICES:
            return CHOICES[choice]
        print("Invalid input. Please try again.")


def determine_winner(user, computer):
    if user == computer:
        return "tie"
    elif (
        (user == "rock" and computer == "scissors") or
        (user == "scissors" and computer == "paper") or
        (user == "paper" and computer == "rock")
    ):
        return "user"
    else:
        return "computer"

def save_history(user, computer, result):
    with open(RESULT_FILE, "a") as file:
        file.write(f"{datetime.now()} | User: {user} | Computer: {computer} | Result: {result}\n")


def show_statistics(stats):
    total = stats["user"] + stats["computer"] + stats["tie"]
    print("\n📊 GAME STATISTICS")
    print(f"Total Rounds   : {total}")
    print(f"User Wins      : {stats['user']}")
    print(f"Computer Wins  : {stats['computer']}")
    print(f"Ties           : {stats['tie']}")

    if total > 0:
        win_rate = (stats["user"] / total) * 100
        print(f"Win Percentage : {win_rate:.2f}%")


# ------------------ MAIN GAME ------------------
def rock_paper_scissors():
    print("\n🎮 Welcome to Rock, Paper, Scissors!")
    
    while True:
        try:
            rounds = int(input("\nEnter number of rounds (Best of N): "))
            if rounds > 0:
                break
            print("Rounds must be positive.")
        except ValueError:
            print("Please enter a valid number.")

    stats = {"user": 0, "computer": 0, "tie": 0}
    current_round = 1

    while current_round <= rounds:
        print(f"\n--- Round {current_round} ---")
        
        user_choice = get_user_choice()
        computer_choice = get_computer_choice()

        print(f"Computer chose: {computer_choice}")
r
s
        winner = determine_winner(user_choice, computer_choice)

        if winner == "user":
            print("✅ You win this round!")
            stats["user"] += 1
        elif winner == "computer":
            print("❌ Computer wins this round!")
            stats["computer"] += 1
        else:
            print("⚖ It's a tie!")
            stats["tie"] += 1

        save_history(user_choice, computer_choice, winner)
        current_round += 1

    # Final Results
    print("\n ------ GAME OVER ------")
    if stats["user"] > stats["computer"]:
        print("🏆 You are the final winner!")
    elif stats["computer"] > stats["user"]:
        print("💻 Computer is the final winner!")
    else:
        print(" The game ended in a tie!")

    show_statistics(stats)
    print("\n📁 Game history saved in 'game_history.txt'")
    print("\n Thank you for playing.")


# ------------------ PROGRAM ENTRY ------------------
if __name__ == "__main__":
    rock_paper_scissors()
