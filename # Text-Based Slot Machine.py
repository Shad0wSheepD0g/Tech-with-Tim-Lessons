# Text-Based Slot Machine
import random
def spin_reels():
    symbols = ['🍒', '🍋', '🍊', '🍉', '⭐', '💎']
    return [random.choice(symbols) for _ in range(3)]

def display_reels(reels):
    print(" | ".join(reels))

def check_winner(reels):
    if len(set(reels)) == 1:
        return "Jackpot! All symbols match!"
    elif len(set(reels)) == 2:
        return "Two symbols match!"
    else:
        return "No match, try again!"

def main():
    print("Welcome to the Text-Based Slot Machine!")
    while True:
        input("Press Enter to spin the reels...")
        reels = spin_reels()
        display_reels(reels)
        result = check_winner(reels)
        print(result)
        play_again = input("Do you want to play again? (yes/no): ").strip().lower()
        if play_again != 'yes':
            print("Thanks for playing! Goodbye!")
            break
if __name__ == "__main__":
    main()