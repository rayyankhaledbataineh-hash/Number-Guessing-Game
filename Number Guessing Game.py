import random


def number_guessing_game():
    print("🎯 Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100.")

    number_to_guess = random.randint(1, 100)
    attempts = 0
    max_attempts = 10

    while attempts < max_attempts:
        guess = input(f"Attempt {attempts + 1} of {max_attempts}. Guess the number: ")

        if not guess.isdigit():
            print("❌ Please enter a valid number.")
            continue

        guess = int(guess)
        attempts += 1

        if guess < number_to_guess:
            print("⬆️ Too low! Try again.")
        elif guess > number_to_guess:
            print("⬇️ Too high! Try again.")
        else:
            print(f"✅ Congratulations! You guessed the number in {attempts} attempts.")
            break
    else:
        print(f"😞 Sorry, you've used all {max_attempts} attempts. The number was {number_to_guess}.")


if __name__ == "__main__":
    number_guessing_game()
