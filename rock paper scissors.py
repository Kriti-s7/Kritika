import random
print("GAME TIME")

print("This is a 5 round Rock, Paper, Scisors game\n")
choices = ["rock","paper","scissors"]
player_score = 0
computer_score = 0
rounds =0

while rounds < 5:
    player = input("Choose rock, paper, or scissors: ").lower()

    if player not in choices:
        print("Invalid choice! Try Again.")
    else:
        computer = random.choice(choices)
        print("Computer: ",computer)

        if player == computer:
            print("It's a tie!")
        elif(
            (player == "rock" and computer == "scissors") or
            (player == "paper" and computer == "rock") or
            (player == "scissors" and computer == "paper")
        ):
            print("You WIN!")
            player_score += 1
        else:
            print("Computer WIN!")
            computer_score +=1

        rounds +=1
        print("Score -> You:", player_score, "|Computer", computer_score)
        print()

if player_score > computer_score:
    print("Final Winner : YOU")
elif player_score < computer_score:
    print("Final Winner : COMPUTER")
else:
    print("Final Winner : TIE")
