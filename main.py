import random

choices = ("rock", "paper", "scissor")

playing = True

while playing:
    computer = random.choice(choices)
    player = None

    while player not in choices:
        player = input("Enter a choice (rock, paper, scissor): ").lower()

    print(f"Player: {player}")
    print(f"Computer: {computer}")

    if player == computer:
        print("It's a tie!")
    elif (player == "rock" and computer == "scissor") or \
         (player == "paper" and computer == "rock") or \
         (player == "scissor" and computer == "paper"):
        print("You won!")
    else:
        print("You lost!")
    
    play_again = input("Play again? (y/n): ").lower()
    
    if play_again != "y":
        playing = False

print("Thanks for playing!")
