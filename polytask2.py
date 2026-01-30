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
#Taking Inputs
car_brand, car_model, fuel = input().split()
plane_brand, plane_model, max_altitude = input().split()
boat_brand, boat_model, capacity = input().split()
drone_brand, drone_model, battery = input().split()

# Creating Objects
car = Car("BMW", 2025, "petrol")
plane = Plane("Indigo", 1987, int(60))
boat = Boat("Titanic", 2025, int(300))
drone = Drone("DJI", "Air3S", int(4276))
fleet = [car, plane, boat, drone]
for Vehicle in fleet:
    print(Vehicle.move())
active = 0

for v in fleet:
    if isinstance(v, Car):
        active += 1
    elif isinstance(v, Plane) and v.max_altitude > 10000:
        active += 1
    elif isinstance(v, Boat) and v.capacity > 0:
        active += 1
    elif isinstance(v, Drone) and v.battery > 20:
        active += 1

print("Active vehicles:", active)
      

   
        