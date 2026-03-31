import random

max = int(input("Enter maximum limit (must be positive)"))
g_num = random.randint(0,abs(max))

guess = -100
num = 0
while g_num != guess:
    guess = int(input("Guess: "))
    num += 1
    if guess > g_num:
        print("Lower num plz")
    elif guess < g_num:
        print("Higher num plz")
    else:
        print(f"Perfect guess after {num} attempts")
        break
