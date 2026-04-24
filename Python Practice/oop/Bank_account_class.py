#class of BankAcount Details with deposite and widrawn

class BankAccount:
    def __init__(self,account_holder,balance): #constructor
        self.account_holder=account_holder
        self.balance=balance
        
    def deposite_ammount(self, diposite): #method for deposite
        self.balance+=diposite
        print("Deposited: ", diposite)
    
    def widrawl_ammount(self, widraw): #method for widrawn
        if widraw<=self.balance:
            self.balance-=widraw
            print("Widrawn ammount: ", widraw)
        else:
            print("No sufficient amount for widraw.")

#display details
b1=BankAccount("python", 10000)

b1.deposite_ammount(5000)
b1.widrawl_ammount(2000)

print("current Balance: ", b1.balance)