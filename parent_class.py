class Person:
    def __init__(self,fname,lname):
        self.firstname=fname
        self.lastname=lname
    def printname(self):
        print(self.firstname, self.lastname)
x=Person("Mohana","Alamuri")
x.printname()
class Student(Person):
    pass
x=Student("Sudhanshu","Koushik")
x.printname()
class Student(Person):
    def __init__(self, fname, lname):
        Person.__init__(self, fname, lname)
class Student(Person):
    def __init__(self, fname, lname):
        super().__init__(fname, lname)
class Student(Person):
    def __init__(self,fname,lname):
        super().__init__(fname,lname)
        self.graduationyear = 2019
class Student(Person):
    def __init__(self,fname,lname,year):
        super().__init__(fname,lname)
        self.graduationyear = year
s=Student("Sudhanshu","Koushik",2019)
print(s.firstname)
print(s.lastname)
print(s.graduationyear)
class Student(Person):
    def __init__(self,fname,lname, year):
        super().__init__(fname,lname)
        self.graduationyear = year
    def welcome(self):
        print("Welcome",self.fname,self.lname,"to the class of",self.graduationyear)
x=Student("Mohana","Alamuri",2019)
print(x)

