import random
secret_number = random.randint(1, 100)
game_over = False

print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 100.")

while not game_over:
    guess = int(input("Make a guess: "))
    
    if guess < secret_number:
        print("Too low.")
    elif guess > secret_number:
        print("Too high.")
    else:
        print(f"You got it! The answer was {secret_number}.")
        game_over = True