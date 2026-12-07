n = int(input("Enter the number of subjects: "))
total = 0
for i in range(n):
    score = float(input(f"Enter the score for subject {i + 1}: "))
    total += score

average = total / n if n > 0 else 0
print(f"The average score is: {average}")   