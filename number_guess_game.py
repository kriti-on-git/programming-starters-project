import random
import os

HIGHSCORE_FILE = "highscore.txt"

def load_highscore():
    if os.path.exists(HIGHSCORE_FILE):
        with open(HIGHSCORE_FILE, "r") as file:
            try:
                return int(file.read())
            except ValueError:
                return None
    return None

def save_highscore(score):
    with open(HIGHSCORE_FILE, "w") as file:
        file.write(str(score))

def play_game():
    number_to_guess = random.randint(1, 100)
    attempts = 0
    highscore = load_highscore()

    print("🎯 Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100.")

    while True:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < number_to_guess:
                print("Too low! Try again.")
            elif guess > number_to_guess:
                print("Too high! Try again.")
            else:
                print(f"🎉 Correct! You guessed it in {attempts} attempts.")
                if highscore is None or attempts < highscore:
                    print("🏆 New high score!")
                    save_highscore(attempts)
                else:
                    print(f"Your best score: {highscore} attempts.")
                break

        except ValueError:
            print("Please enter a valid number.")

def main():
    while True:
        play_game()
        again = input("Play again? (y/n): ").strip().lower()
        if again != 'y':
            print("Goodbye! 👋")
            break

if __name__ == "__main__":
    main()
