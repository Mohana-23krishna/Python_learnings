class Vehicle:
   def __init__(self, brand, model):
      self.brand=brand
      self.model=model
   def move(self):
      pass
class Car(Vehicle):
   def __init__(self, brand, model, fuel):
      self.brand=brand
      self.model=model
      self.fuel=fuel
   def move(self):
      return("Car is driving on the road")
class Plane(Vehicle):
   def __init__(self, brand, model, max_altitude):
      self.brand=brand
      self.model=model
      self.max_altitude=max_altitude
   def move(self):
      return(f"the plane is flying at {self.max_altitude} feet")
class Boat(Vehicle):
   def __init__(self, brand, model, capacity):
      self.brand=brand
      self.model=model
      self.capacity=capacity
   def move(self):
      return("Boat is moving with {self.capacity} of passengers")
class Drone(Vehicle):
    def __init__(self, brand, model, battery):
      self.brand=brand
      self.model=model
      self.battery=battery
    def move(self):
      if(self.battery>20):
         print("Drone is hovering")
      else:
         print("Drone battery is low, can not fly")
# Creating Objects
car = Car("BMW", 2025, "petrol")
plane = Plane("Indigo", 1987, int(60))
boat = Boat("Titanic", 2025, int(300))
drone = Drone("DJI", "Air3S", int(4276))
fleet = [car, plane, boat, drone]
for Vehicle in fleet:
    print(Vehicle.move())
      

   
        