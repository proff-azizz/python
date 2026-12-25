

## Types of constructor 
##1 default constructor : THis is created by python for us automatically 
class student:
    def __init__(self):
        pass 

## parameterized constructor
class data:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
s1=data("Aziz",97)
print(s1.name,s1.marks)

s2=data("sangam",96)
print(s2.name,s2.marks)