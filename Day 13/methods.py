## methods are function that belong to objects 
## Creating class 
class student:
    def __init__(self,fullname):
        self.name=fullname
    def hello(self):
            print("HELLO !",self.name)
s1=student(str(input("Enter ur name: ")))
s1.hello()