import random 

print("_____Number Guessing Game_____")

secret_number = random.randint(1,100)

attempts = 5

for i in range(attempts):
    guess = int(input(f"Attempt {i+1}/5- Enter you guess:"))

    if guess == secret_number:
        print("Congratulation! You guessed the number!")

    elif guess > secret_number:
        print("Lower")

    elif guess < secret_number:
        print("Higher")
    
else:
    print("Game Over!")
    print("The number was:", secret_number)
