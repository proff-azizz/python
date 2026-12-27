## private(like) attributes and methods
# python attributes and methods are meant to be used only within the class and are not accessible from outside the class
class account:
    def __init__(self,acc_no):
        self.acc_no=acc_no
        print("account number is:",acc_no)
    def __acc_pass(self):
        self.acc_pass="hello"
    def stored_passw(self):
        self.__acc_pass()
        print(self.acc_pass)
    
user=account(12345)
user.stored_passw()
print(user.__acc_pas("hari")) ## THis wont bew able to access the __acc_pass method


