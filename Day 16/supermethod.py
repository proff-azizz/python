## Super() method is used to access methods of the parent class
class Car:
    def __init__(self, brand):
        self.brand = brand


class Maruti(Car):
    def __init__(self, brand, model):
        super().__init__(brand)
        self.model = model


car1 = Maruti("Suzuki", "Swift")

print(car1.brand)
print(car1.model)