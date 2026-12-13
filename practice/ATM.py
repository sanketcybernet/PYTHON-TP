blance = int (20000)
def check_blance():
  print(f"Your Blance Is :- {blance}")

def Deposite():
  global blance # add the global blance beacuse the initial blance 
  deposite = int(input("Enter Your Amount:-"))
  blance = blance + deposite
  print(f"Your Current Blance Is :- {blance}")

def Withdraw():
  global blance
  withdraw = int(input("Enter Your Amount:-"))
  blance = blance-withdraw
  print(f"Your Current Blance Is :- {blance}")
def atm():
  while True:
     print("---------- BANK MENU ----------")
     print("1.Check Blance \n2.Deposit \n3.Withdraw \n4.Cancle ")
     try:
      Choice = int(input("Select 1 To 4:- "))
      if Choice == 1:
       check_blance()
      elif Choice == 2:
       Deposite()
      elif Choice == 3:
       Withdraw()
      elif Choice == 4:
       print("exit")
      else:
       print("Wrong Choice Try Again")
       break
     except ValueError:
      print("Enter Only Numeric Value!!")
atm()