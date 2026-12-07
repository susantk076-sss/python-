import random
names = []
n = int(input("Enter the number of people: "))
for i in range(n):
    name = input(f"Enter the name of person {i + 1}: ")
    names.append(name)
winner = random.choice(names)
print("\n Parchi result")
print(f"The winner is: {winner}")

# every time you run the program, it will randomly select a winner from the list of names entered by the user.