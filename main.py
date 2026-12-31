
import random
import string
from collections import Counter


# NUMBER GUESSING GAME

def play_game():

    print("\n===== NUMBER GUESSING GAME =====")

    secret_number = random.randint(1, 100)

    attempts = 7
    score = 100

    print("Guess a number between 1 and 100")
    print("You have 7 attempts!")

    while attempts > 0:

        try:
            guess = int(input("\nEnter your guess: "))

        except ValueError:
            print("Invalid input! Enter a whole number.")
            continue

        if guess < 1 or guess > 100:
            print("Enter a number between 1 and 100.")
            continue

        attempts -= 1

        if guess == secret_number:

            print("\nCongratulations! Correct guess!")
            print("Your score:", score)

            return score

        elif guess < secret_number:

            print("Too low! Try higher.")

        else:

            print("Too high! Try lower.")

        score -= 10

        print("Remaining attempts:", attempts)

    print("\nGame Over!")
    print("Correct number was:", secret_number)
    print("Your score: 0")

    return 0


# WORD COUNTER

def count_words(path):

    try:

        with open(path, "r", encoding="utf-8") as file:
            text = file.read().lower()

    except FileNotFoundError:

        print("File not found:", path)
        return None

    text = text.translate(
        str.maketrans("", "", string.punctuation)
    )

    words = text.split()

    counts = Counter(words)

    print("\n===== WORD COUNTER =====")

    print("Total words:", sum(counts.values()))

    print("Unique words:", len(counts))

    print("\nTop 10 Most Common Words:")

    print("-------------------------")
    print(f"{'Word':<15}{'Count':>5}")
    print("-------------------------")

    for word, number in counts.most_common(10):

        print(f"{word:<15}{number:>5}")


# MAIN MENU

def main():

    best_score = 0

    while True:

        print("\n==============================")
        print("       PROJECT 02")
        print("==============================")

        print("1. Play Number Guessing Game")
        print("2. Count Words in a File")
        print("3. Quit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            score = play_game()

            if score > best_score:

                best_score = score

            print("Best Score:", best_score)

        elif choice == "2":

            count_words("sample.txt")

        elif choice == "3":

            print("\nThank you for playing!")
            print("Best Score:", best_score)
            break

        else:

            print("Invalid choice! Try again.")


# START PROGRAM

if __name__ == "__main__":

    main()
