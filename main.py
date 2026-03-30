import random

choices = {"r": "rock", "p": "paper", "s": "scissors"}


def get_user_choice():
    while True:
        user = input("\nEnter (r)ock, (p)aper, (s)cissors: ").lower()
        if user in choices:
            return user
        else:
            print("❌ Invalid input! Use r / p / s")


def get_winner(user, computer):
    if user == computer:
        return "draw"
    elif (user == "r" and computer == "s") or \
         (user == "p" and computer == "r") or \
         (user == "s" and computer == "p"):
        return "user"
    else:
        return "computer"


def play_game():
    user_score = 0
    comp_score = 0
    round_no = 1

    print("🎮 Rock Paper Scissors (First to 2 wins)\n")

    while user_score < 2 and comp_score < 2:
        print(f"\n--- Round {round_no} ---")

        user = get_user_choice()
        computer = random.choice(list(choices.keys()))

        print(f"👉 You: {choices[user]}")
        print(f"🤖 Computer: {choices[computer]}")

        result = get_winner(user, computer)

        if result == "draw":
            print("🤝 Draw!")
        elif result == "user":
            print("✅ You win this round!")
            user_score += 1
        else:
            print("❌ Computer wins this round!")
            comp_score += 1

        print(f"📊 Score → You: {user_score} | Computer: {comp_score}")
        round_no += 1

    print("\n🏁 Game Over")
    if user_score > comp_score:
        print("🎉 You WON the game!")
    else:
        print("😢 Computer WON the game!")


def main():
    while True:
        play_game()
        again = input("\nPlay again? (y/n): ").lower()
        if again != 'y':
            print("👋 Bye!")
            break


if __name__ == "__main__":
    main()