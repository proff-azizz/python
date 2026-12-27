## used to delete object properties or object itself 
class student:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    
st1=student("aziz",19)
print(st1.name,st1.age)
del st1.name
print(st1.name)   ## This throws an error because st1.name is already deleted 
