import random
num = random.randint(1, 100)
tries = 0
print("Welcome to the Number Guessing Game!")
while True:
    guess = int(input("Enter your guess (between 1 and 100): "))
    tries += 1
    
    if guess < num:
        print("Too low! Try again.")
    elif guess > num:
        print("Too high! Try again.")
    else:
        print(f"Congratulations! You've guessed the number {num} in {tries} tries.")
        break