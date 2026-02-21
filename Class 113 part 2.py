import random
while True:
    user_action = input("Enter a choice (rock, paper, scissors): ")
    possible_actions = ["rock", "paper", "scissors"]
    computer_action = random.choice (possible_actions)
    if user_action == computer_action:
        print("It is a tie")
    elif user_action == "rock":
        if computer_action == "scissors":
            print("Rock smashes scissors!! You win!")
        else:
            print("Paper covers rock!! Computer wins!")
    elif user_action == "paper":
        if computer_action == "rock":
            print("Paper covers rock!! You win!")
        else:
            print("Scissors cut paper!! Computer wins!")
    elif user_action == "scissors":
        if computer_action == "paper":
            print("Scissors cut paper!! You win!")
        else:
            print("Rock smashes scissors!! Computer wins!") 
    play_again = input("Do you want to play again. yes or no")
    if play_again == "no":
        break  