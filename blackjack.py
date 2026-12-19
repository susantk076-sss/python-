# lets make a simple blackjack game using concept you have learned: functions,loops,random,if-else,lists,and inputs..


import random

def calculate_score(cards):
    score = sum(cards)
    # If we have a an ace (11) and the score is over 21, we should count the ace as 1 instead of 11
    if 11 in cards and score > 21:
        cards.remove(11)
        cards.append(1)
        score = sum(cards)
    return score

def blackjack():
    cards = [2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11]  # Cards in the deck
    player = [random.choice(cards), random.choice(cards)]  # Player's initial hand
    computer = [random.choice(cards), random.choice(cards)]  # Computer's initial hand
    game_over = False

    while not game_over:
        player_score = calculate_score(player)
        computer_score = calculate_score(computer)

        print(f"Your cards: {player}, current score: {player_score}")
        print(f"Computer's first card: {computer[0]}")

        if player_score == 21 or computer_score == 21 or player_score > 21:
            game_over = True
        else:
            should_continue = input("Type 'y' to get another card, type 'n' to pass: ")
            if should_continue == 'y':
                player.append(random.choice(cards))
            else:
                game_over = True

                while computer_score < 17:
                    computer.append(random.choice(cards))
                    computer_score = calculate_score(computer)
                print(f"Your final hand: {player}, final score: {player_score}")
                print(f"Computer's final hand: {computer}, final score: {computer_score}")

                if player_score > 21:
                    print("You went over. You lose 😭")
                elif computer_score > 21:
                    print("Computer went over. You win 😁")
                elif player_score < computer_score:
                    print("You lose 😭")
                else:
                    print("It's a draw 🙃")

blackjack()  # Restart the game after it ends                        


