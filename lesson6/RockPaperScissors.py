import random
while True:
    user = input("Choose rock, paper of scissors\n") 
    computer = random.choice(["rock","paper","scissors"])

    print ("You: " ,user)
    print("computer:" ,computer)

    if user == computer:
        print("Its a tie!")
    elif (user == "rock" and computer == "scissors") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissors" and computer == "paper"):
        print(":)!!!!YOU WIN!!!! :)")
    else:
        print("You lose!, better luck next time!")

    play = input("Play again? (yes/no): ")
    if play !="yes":
        break