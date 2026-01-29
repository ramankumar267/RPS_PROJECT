import random
from game_logic import determine_winner
from assets import OPTIONS, HAND_ART

def start_game():
    user_score = 0
    computer_score = 0

    print("Welcome to Rock Paper Scissors!")

    while True:
        print(f"\nScore -> You: {user_score} | Computer: {computer_score}")
        choice = input("Type Rock, Paper, Scissors (or 'q' to quit): ").lower()

        if choice == 'q':
            break
        if choice not in OPTIONS:
            print("Invalid choice, please try again.")
            continue

        comp_choice = random.choice(OPTIONS)

        # Show the visual art
        print(f"\nYou chose:\n{HAND_ART[choice]}")
        print(f"Computer chose:\n{HAND_ART[comp_choice]}")

        # Check results
        result = determine_winner(choice, comp_choice)

        if result == "tie":
            print("It's a draw! 🤝")
        elif result == "user":
            print("You won this round! 🎉")
            user_score += 1
        else:
            print("Computer won this round! 🤖")
            computer_score += 1

    print("\nFinal Results:")
    print(f"User: {user_score} | Computer: {computer_score}")
    print("Thanks for playing!")

if __name__ == "__main__":
    start_game()