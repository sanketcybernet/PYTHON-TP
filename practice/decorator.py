# def decorator(func):
#     def wrapper():
#         print("Function start")
#         func()
#         print("Function end")
#     return wrapper

# @decorator
# def hello():
#     print("Hello Bro!")

# hello()

import random

choices = ["Rock", "Paper", "Scissors"]

while True:
    user = input("Enter Rock, Paper or Scissors (or Exit): ").capitalize()

    if user == "Exit":
        break

    computer = random.choice(choices)

    print("Computer:", computer)

    if user == computer:
        print("Draw!")

    elif user == "Rock" and computer == "Scissors":
        print("You Win!")

    elif user == "Paper" and computer == "Rock":
        print("You Win!")

    elif user == "Scissors" and computer == "Paper":
        print("You Win!")

    elif user in choices:
        print("Computer Wins!")

    else:
        print("Invalid Choice!")