class Dog:
    """A sample dog class to demonstrate classes and objects"""
    #constructor/initializer:called when we create a new dog object
    def __init__(self, name, age, breed):
        self.name = name #dogs name
        self.age = age #dogs age
        self.breed = breed #dogs breed
        self.is_hungry = True #default state(boolean)
    #methd : makes the dog bark
    def bark(self):
        return f"{self.name}says: boww"
    #method : feed the dog(changes the internal state)
    def feed(self):
        if self.is_hungry:
            self.is_hungry="False"
            return f"you fed {self.name}.{self.name}is no longer hungry"
        else:
            return f"{self.name}is not hungry right now" 
    #method : makes the dog celebrate its birthday(changes age)
    def celebrate_birthday(self):
        return f"Happy birthday,{self.name}! Now{self.name}is{self.age} years old" 
    #special method:string representation of the object
    def __str__(self):
        hunger= "hungry" if self.is_hungry else "not hungry"
        return f"{self.name} ({self.breed}),Age:{self.age},{hunger}"
#creating objects from class
if __name__=="__main__":
    dog1 = Dog(name="snoofy",age=1,breed="Golden retriever")
    dog2 = Dog(name="Luna",age=2,breed="Lab")
    dog3 = Dog(name="Buddy",age=3,breed="Pomernian")
#printing the info
    print(dog1)
    print(dog2)
    print(dog3)
#call the method
    print(dog1.bark())
    print(dog2.feed())
    print(dog2.feed())
#celebrate its birthday
    print(dog1.celebrate_birthday())
    print(dog2.celebrate_birthday())