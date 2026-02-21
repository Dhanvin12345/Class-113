import random

num = random.randint(10,20)

while True:
    guess = int(input("Enter the best guess"))
    if num == guess:
        print("You win the game")
        break
    else:
        print("Bad luck,try again")