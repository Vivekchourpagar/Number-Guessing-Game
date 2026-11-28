
import random

print("===== NUMBER GUESSING GAME =====")

# Generate a random number between 1 and 100
secret_number = random.randint(1, 100)

attempts = 0

print("I have selected a number between 1 and 100.")
print("Try to guess the correct number!")

while True:

    guess = int(input("\nEnter your guess: "))

    attempts = attempts + 1

    if guess > secret_number:
        print("Too High! Try a smaller number.")

    elif guess < secret_number:
        print("Too Low! Try a bigger number.")

    else:
        print("\nCongratulations! You guessed the correct number.")
        print("The correct number is:", secret_number)
        print("Total attempts:", attempts)
        break
