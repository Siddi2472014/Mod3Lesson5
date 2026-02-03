import random
computer_choice = random.choice(['rock', 'paper', 'scissors'])
print("Welcome to Rock, Paper, Scissors!")
while True:
    user_choice = input("Please enter your choice in lowercase(rock, paper, scissors): ").lower()
    if user_choice == computer_choice:
        print(f"It's a tie! Both chose {user_choice}.")
    elif (user_choice=='rock' and computer_choice=='scissors'):
        print("You win, the computer chose scissors!")
    elif (user_choice=='rock' and computer_choice=='paper'):
        print("You lose, the computer chose paper!")
    elif (user_choice=='paper' and computer_choice=='rock'):
        print("You win, the computer chose rock!")
    elif (user_choice=='scissors' and computer_choice=='paper'):
        print("You win, the computer chose paper!")
    elif (user_choice=='scissors' and computer_choice=='rock'):
        print("You lose, the computer chose rock!")
    elif (user_choice=='paper' and computer_choice=='scissors'):
        print("You lose, the computer chose scissors!")
    else:
        print("Invalid input, please try again.")
    play_again = input("Do you want to play again?Enter in lowercase (yes/no): ").lower()
    if play_again != 'yes':
        print("Thank you for playing!")
        break