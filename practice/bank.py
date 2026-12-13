class Bank:
    def __init__(self,Acoount_Number,bal):
        self.Acoount_Number = Acoount_Number
        self.bal = bal

    def Deposite(self,amount):
        self.bal = bal+amount
        print("Blance = ",self.bal)

    def get_blance(self):
        print("Blance =",self.bal)
        

Acoount_Number = 10000
bal = 2000
amount = 5000
b1 = Bank(Acoount_Number,bal)
b1.Deposite(amount)
b1.get_blance()
