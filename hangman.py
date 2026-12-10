import random
words = ["python", "java", "kotlin", "javascript"]
word = random.choice(words)
display = ["_"] *len(word)
lives = 6
while lives > 0 and "_" in display:
    print("\n" + " ".join(display))
    print("You have", lives, "lives left.")
    guess = input("Guess a letter: ").lower()
    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                display[i] = guess
                print("Good guess!")
    else:
        lives -= 1
        print("Wrong guess!")
        if "_" not in display:
            print("Congratulations! You guessed the word:", word)
            print("You win!")
             