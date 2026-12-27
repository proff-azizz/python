class Car:
    def name(self,name):
        self.name=name
        
    def model(self,model):
        self.model=model

class maruti(Car):     
    def color(self,color):
        self.color=color
class company(maruti):
    def company(self,company):
        self.company=company

car1=company()
car1.name("suzuki")
car1.model("Diesel")
car1.color("black")
car1.company("TaTa")
print(car1.name)
print(car1.model)
print(car1.color)
print(car1.company)
## this is an example of multi level inheritance