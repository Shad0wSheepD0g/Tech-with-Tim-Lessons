# Text-Based Slot Machine
MAX_BET = 1000  # Maximum bet amount
MIN_BET = 1     # Minimum bet amount

import random

def deposit():
    while True:
        amount = input("How much would you like to deposit? $")
        if amount.isdigit() and int(amount) > 0:
            if MIN_BET <= int(amount) <= MAX_BET:
                print(f"You have successfully deposited ${amount}.")
                break
            else:
                print(f"Please enter an amount between ${MIN_BET} and ${MAX_BET}.")
            amount = int(amount)
        else:
            print("Please enter a valid numerical amount greater than 0.")
    
    return amount

def spin_reels():
    symbols = ['🍒', '🍋', '🍊', '🍉', '⭐', '💎']
    return [random.choice(symbols) for _ in range(3)]

def display_reels(reels):
    print(" | ".join(reels))

def check_winner(reels):
    if len(set(reels)) == 1:
        amount = (int (amount)) * 2
        return "Jackpot! All symbols match! You won " + str (int(amount)) + " dollars!"
    elif len(set(reels)) == 2:
        amount = (int (amount)) * 1.5
        return "Two symbols match! You won " + str(int(amount)) + " dollars!"
    else:
        return "No match, try again!"

def main():
    print("Welcome to the Text-Based Slot Machine!")
    while True:
        deposit()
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