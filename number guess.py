import random
tries = 0
print("WELCOME TO GUESS THE NUMBER\n")
number = random.randint(1,100)
while True:
    guess = int(input("Enter your guess: "))
    tries += 1

    if guess>number:
        print("Too High make another guess\n")
    elif guess<number:
        print("Too Low make another guess\n")
    else:
        print("You guessed the number\n")
        break
print(f"Number {number} was guessed in {tries} attempts")
    
