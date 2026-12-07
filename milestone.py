import random
participants = []
n = int(input("Enter the number of participants: "))
for i in range(n):
    name = input(f"Enter the name of participant {i + 1}: ")
    participants.append(name)

if len(participants) > 0:
    winner = random.choice(participants)
    print("\n Lottery result")
    print(f"The winner is: {winner}")
else:
    print("No participants entered. Cannot select a winner.")