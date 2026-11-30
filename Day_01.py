# print("Hello World")

# Q1 check grater number
# a = int(input("Enter a first Number:-"))
# b = int(input("Enter a second Number:-"))
# if a>b:
#     print("It is greater")
# else:
#     print("it not greater")

# Q2 collect input to user 
# age = int(input("Enter your Age:-"))

# if age>=18:
#     print("You eligible to vote")
# else:
#     print("you not eligible to vote")

# min_balance = 2000
# balance = 8000
# amount = int(input("Enter Amount :- "))
# if amount >= min_balance:
#     print("Invalid")
# elif amount<0:
#     print("Please Enter Valid Amount")
# elif (balance - amount < min_balance):
#     print("Invalid")
# else:
#     print(f"Current Blance is :- {balance-amount}")
'''
a = int(input("Enter First Number:-"))
b = int(input("Enter Second Number:-"))
while True:
 print("1.ADDITION\n2.SUBTRACTION\n3.DIVISION\n4.MULTIFICATION")
 choice = int(input("Enter Your Choice :-"))
 if choice == 1:
    print(f"Addition :- {a+b}")
 elif choice == 2:
    print(f"Subtraction :- {a-b}")
 elif choice == 3:
    print(f"Division :-{a/b}")
 elif choice == 4:
    print(f"Multification :-{a*b}")
 else:
    print("Wrong Choice")
'''

blance = int (20000)
while True:
    print("1.Check Blance \n2.Deposit \n3.Withdraw \n4.Cancle ")
    Choice = int(input("Select 1 To 4: "))
    if Choice == 1:
        print(f"Your Blance Is :- {blance}")
    elif Choice == 2:
        deposite = int(input("Enter Your Amount:-"))
        blance = blance+deposite
        print(f"Your Current Blance Is :- {blance}")
    elif Choice == 3:
        withdraw =int(input("Enter Your Amount:-"))
        blance = blance - withdraw
        print(f"Your Current Blance Is :-{blance}")
    elif Choice == 4:
        print("exit")
        break
    else:
        print("Wrong Choice Try Again")

