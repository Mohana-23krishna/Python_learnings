class Person:
    def __init__(self, name, age):
        self.name=name
        self.__age=age #here we have given "__age" because it is a private property attribute
    def get_age(self):
        return self.__age
    
    def set_age(self, age):
        if(age>0):
            self.__age=age
        else:
            print("Age must be positive")

p1=Person("Mohana",21)
print(p1.name)
print(p1.get_age()) #Since it is private property attribute it cant be accessed outside the class

p1.set_age(21)
print(p1.get_age())
