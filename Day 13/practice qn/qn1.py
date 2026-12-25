##  a student class that takes name and marks of 3 subjects as arguments in consstructor. THen create a method to print the average
## CCreatelass creation
class student:
    def __init__(self,sub1,sub2,sub3,m1,m2,m3):
        self.sub1=sub1
        self.sub2=sub2
        self.sub3=sub3
        self.marks1=m1
        self.marks2=m2
        self.marks3=m3
    def avg(self):
        self.avg=(self.marks1+self.marks2+self.marks3)/3   
        print("The average of three subjects marks is:",self.avg)
## stores the value
sub1=str(input("SUbject 1: "))
sub2=str(input("SUbject 2: "))
sub3=str(input("SUbject 3: "))
m1=int(input("Marks 1: "))
m2=int(input("Marks 2: "))
m3=int(input("Marks 3: "))
## Creating an object 
average=student(sub1,sub2,sub3,m1,m2,m3)
# calling It's method
average.avg()