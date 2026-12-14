import random 
choices = ["rock", "paper", "scissors"]
player_score = 0
computer_score = 0

print("welcome to rock, paper, scissors, best of three wins!!!")

while computer_score < 3 and player_score < 3:
    computer = random.choice(choices)
    player = input("rock, paper, scissors which is it? \n").lower()
    if player not in choices:
        print("invalid choice, pick again")
    print(f"computer chose {computer}")

    if computer == player:
        print("tie")
    elif (computer == "rock" and player == "scissors") or \
    (computer == "scissors" and player == "paper") or \
    (computer == "paper" and player == "rock"):
        print("computer won this round\n")
        computer_score +=1 
    else:
        print("you won this round\n")
        player_score +=1
    print(f"your score {player_score} | computer score {computer_score}")

if computer_score == 3:
    print("computer won!!!")
else:
    print("you won!!!")
