import random
number = str(random.randint(0,9))
print("Guess the number from 0 to 9")
while True:
    guess = input("Enter your guess\n")

    if guess == number:
        print ("You win! The number was",number)
        break
    else:
        print("Wrong guess! Try again :( )")