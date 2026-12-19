secret = 26
max_attempts = 7
count = 0
guess = 0

print("=" * 42)
print(" 🎮 NUMBER GUESSING GAME!!!!")
print("=" * 42)
print("I have a secret number between 1 and 50.")
print("You have 7 attempts to guess it.")
print("After each wrong guess I will give you a hint.")
print()

while count < max_attempts and guess != secret:
    guess = int(input("Your guess: "))
    count += 1
    
    # This part must be indented inside the while loop:
    if guess == secret:
        print("You win!")
    else:
        diff = abs(secret - guess)
        if diff >= 20:
            print("Ice cold")
        elif diff >= 10:
            print("Cold")
        elif diff >= 5:
            print("Warm")
        else:
            print("Hot")

    if guess != secret:
                   print("Game Over! The secret number was", secret)