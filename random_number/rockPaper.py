import random

options = ("rock", "paper", "scissors")

playing = True


while playing:
    computer = random.choice(options)
    player = None
    while player not in options:
        player = input("Please enter your choice(rock, paper , scissors ):")
    
    

    if player == "rock" and computer == "scissors":
        print("You win!")
            
    elif player == "scissors" and computer == "paper":
            print("You win!")
    elif player == "paper" and computer == "rock":
            print("you win ")
    elif computer == player:
            print("Same choice game tied!")
    else:
            print("you lost!")

    
    print(f"Your choice:{player}")
    print(f"Computer choice:{computer}")

    if not input("Want to play again?y/n").lower() == "y":
        playing = False
        
