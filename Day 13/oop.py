## Constructor 
## All classes have a function called __init__() which is always executed when the object is being initialized 
## __init__function 
class student:
    def __init__(self,name):
        self.name=name
        print("Adding new student to Database")
s1=student("Aziz")
print(s1.name)
s2=student("sangam")
print(s2.name)
s3=student("Ushaa")
print(s3.name)


## Typ