import random
num=random.randint(1, 100)
print("Welcome to the Number Guessing Game!")
while True:
    guess=int(input("Please enter your guess (between 1 and 100): "))
    if guess == num:
        print("Congratulations! You guessed the number correctly.")
        break
    else:
        print("Your number is wrong please try again.")