#making a class that act like a simple ATM machine 
class Account:
    
    def __init__(self, account_No, account_holder, balance=0): #constructor 
        self.account_No=account_No
        self.account_holder=account_holder
        self.balance=balance
        
    def deposite(self, amount):  #method for depositing the amount
        if amount<0:
            print("Invalid Amount.")
        else:
            self.balance+=amount
            print("\nDeposited successfully.")
            
    def widrawl(self, amount):  #method for widrawl the amount 
        if amount<0:
            print("Invalid amount.")
        elif self.balance<amount:
            print("Insufficient Balance.")
        else:
            self.balance-=amount 
            print("\nwidrawl successfully.")
            
    def CheckBalance(self):   #method for check balance 
        print(f"\nYour Current Balance: ${self.balance}") 
    
#method calling and object making     
acc=Account(101, "NoOne", 10000)
acc.deposite(5000)
acc.widrawl(3000)
acc.CheckBalance()
        