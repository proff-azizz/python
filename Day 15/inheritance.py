## when one (child/derived) derives the properties and menthods of another class(Parent/base)
class Car:
    def name(self,name):
        self.name=name
        
    def model(self,model):
        self.model=model

class maruti(Car):     
    def color(self,color):
        self.color=color

car1=maruti()
car1.name("suzuki")
car1.model("Diesel")
car1.color("black")
print(car1.name)
print(car1.model)
print(car1.color)
## this is an example of single inheritance