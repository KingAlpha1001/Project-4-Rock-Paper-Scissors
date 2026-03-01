import random #importing the random module to generate random numbers
print("Welcome to Rock Paper Scissors Game!")
rock = ''' Rock 
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)

'''
paper = ''' Paper
    _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)

'''

scissors = ''' Scissors

    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)

'''

user_choice = input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors. \n")
if user_choice == "0":
    print(rock)
elif user_choice == "1":
    print(paper)
elif user_choice == "2":
    print(scissors)
else:
    print("Invalid input. Please choose 0, 1, or 2.")

computer_choice = random.randint(0, 2)
if computer_choice == 0:
    print("Computer chose: Rock")
    print(rock)
elif computer_choice == 1:
    print("Computer chose: Paper")
    print(paper)
elif computer_choice == 2:
    print("Computer chose: Scissors")
    print(scissors)

if user_choice == "0" and computer_choice == 2:
    print("You win!")   
elif user_choice == "0" and computer_choice == 1:
    print("You lose!")
elif user_choice == "1" and computer_choice == 0:
    print("You win!")
elif user_choice == "1" and computer_choice == 2:
    print("You lose!")
elif user_choice == "2" and computer_choice == 1:
    print("You win!")
elif user_choice == "2" and computer_choice == 0:
    print("You lose!")
elif user_choice == computer_choice:
    print("It's a draw!")

print("Thanks for playing Rock Paper Scissors Game!")