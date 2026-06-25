import random


def get_attempts(difficulty):
    """Return the number of attempts based on the selected difficulty."""

    if difficulty == 1:
        return 10
    elif difficulty == 2:
        return 7
    else:
        return 5


def get_difficulty():
    """Validate and return the user's difficulty choice."""

    while True:
        try:
            print("\nChoose Difficulty")
            print("1. Easy")
            print("2. Medium")
            print("3. Hard")

            level = int(input("Enter choice: "))

            if level not in [1, 2, 3]:
                print("❌ Please choose a difficulty between 1 and 3.")
            else:
                return level

        except ValueError:
            print("❌ Please enter a valid number.")


def generate_secret_number():
    """Generate and return a random number between 1 and 100."""

    return random.randint(1, 100)


def get_guess():
    """Validate and return the user's guess."""

    while True:
        try:
            num = int(input("Guess a number: "))

            if num not in range(1, 101):
                print("❌ Please enter a number between 1 and 100.")
            else:
                return num

        except ValueError:
            print("❌ Please enter a valid number.")


def play(attempts):
    """Run the game loop and return the final result."""

    # Generate a random number for the current game
    secret_num = generate_secret_number()

    # Store original attempts for statistics
    original_attempts = attempts

    while attempts > 0:

        # Get a validated guess from the user
        guess = get_guess()

        if guess > secret_num:
            print("📈 Too High!")

        elif guess < secret_num:
            print("📉 Too Low!")

        else:
            attempts_used = original_attempts - attempts + 1

            print("🎉 You guessed it right!")

            return (
                f"🎉 Congratulations!\n"
                f"You guessed the correct number in {attempts_used} attempts."
            )

        # Reduce attempts after an incorrect guess
        attempts -= 1

        print(f"Attempts left: {attempts}")

    return (
        f"❌ Game Over!\n"
        f"The correct number was {secret_num}."
    )


# Display game title
print("\n==================================")
print("      NUMBER GUESSING GAME")
print("==================================")

print("1. Easy   - 10 Attempts")
print("2. Medium - 7 Attempts")
print("3. Hard   - 5 Attempts")


# Main program loop
while True:

    # Get difficulty and corresponding attempts
    difficulty = get_difficulty()
    attempts = get_attempts(difficulty)

    # Start a new game
    result = play(attempts)

    # Display game result
    print(result)

    # Ask the user whether to play again
    while True:
        again = input(
            "\nDo you want to play again? (Y/N): "
        ).upper()

        if again in ["Y", "N"]:
            break

        print("❌ Please enter Y or N.")

    if again == "N":
        print("Thank you for playing!")
        break