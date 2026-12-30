class student:
    def __init__(self,phy,chem,maths):
        self.phy=phy
        self.chemistry=chem
        self.maths=maths
        
    @property
    def calcPercentage(self):
        return str((self.phy+self.chemistry+self.maths)/3)+"%"
marks=student(94,95,93)
print(marks.calcPercentage)

marks=student(67,98,93)
print(marks.calcPercentage)