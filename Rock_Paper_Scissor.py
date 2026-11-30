import random

while True:
    print("\n1.Rock\n2.Paper\n3.Scissors\n4.Exit")

    user = int(input("Enter your choice: "))

    if user == 4:
        break

    computer = random.randint(1, 3)
    print("Computer choice:", computer)

    if user == computer:
        print("Draw!")

    elif user == 1 and computer == 3:
        print("You Win!")

    elif user == 2 and computer == 1:
        print("You Win!")

    elif user == 3 and computer == 2:
        print("You Win!")

    elif user in [1, 2, 3]:
        print("Computer Wins!")

    else:
        print("Invalid Choice!")