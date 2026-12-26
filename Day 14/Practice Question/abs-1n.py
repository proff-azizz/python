## Create account class with 2 attributes- balance & account no.
## create methods for debit,credit and printing the balance 

class account:
    def __init__(self):
        self.a_n=int(input("Enter your account_no: "))
        self.balance=int(input("Enter your balance: "))
        
    def debit(self):
        self.value=int(input("Enter how much do you want to withdraw: "))
        self.balance-=self.value
        
    def credit(self):
        self.value=int(input("Enter how much do you want to deposit: "))
        self.balance+=self.value
    def print_balance(self):
        print("Your balance is:",self.balance)
        
user=account()
user.debit()
user.credit()
user.print_balance()