class Vehicle:
    def __init__(self, brand, model):
        self.brand=brand
        self.model=model
    def move(self):
        print("move")
class Car(Vehicle):
    pass
class Boat(Vehicle):
    def move(self):
        print("Sail")
class Plane(Vehicle):
    def move(self):
        print("fly")
car1=Car("BMW",1985)
boat1=Boat("Ibiza","Touring 20")
plane1=Plane("Boeing",747)
for x in (car1,boat1,plane1):
    print(x.model)
    print(x.brand)
    x.move()