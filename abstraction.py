## Hiding the implementation of a class and only showing the essential features to the user 
class car:
    def __init__(self):
        self.acc=False
        self.brake=False
        self.clutch=False
        print("Car is OFF....")
    def start(self):
        self.acc=True
        self.clutch=True
        print("Car started......")
    # def stop(self):
    #     self.brake=True
    #     self.acc=False
    #     print("Car is stopped..")

car1=car()
car1.start()
# car1.stop()