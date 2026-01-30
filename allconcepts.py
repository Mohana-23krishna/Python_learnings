# --------------------------------------------------------------
# SMART CITY SERVICE SYSTEM (All Python Concepts in ONE Program)
# --------------------------------------------------------------

print("WELCOME TO THE SMART CITY SERVICE SYSTEM\n")

# --------------------------------------------------------------
# 1. VARIABLES, DATA TYPES, USER INPUT
# --------------------------------------------------------------

user_name = input("Enter your name: ")
age = int(input("Enter your age: "))
city = input("Enter your city: ")

print("\nHello", user_name, "from", city)

# --------------------------------------------------------------
# 2. LIST, TUPLE, DICTIONARY (Storing city data)
# --------------------------------------------------------------

services = ["Bus", "Metro", "Water", "Electricity"]  # List
zones = ("North", "South", "East", "West")           # Tuple
city_info = {
    "population": 500000,
    "state": "Andhra Pradesh",
    "famous_for": "Education and Culture"
}

print("\nAvailable Services:", services)
print("City Zones:", zones)
print("City Info:", city_info)

# --------------------------------------------------------------
# 3. FUNCTION (Utility)
# --------------------------------------------------------------

def calculate_bill(units, rate):
    return units * rate

# --------------------------------------------------------------
# 4. OOPS STARTS: Abstraction + Inheritance + Polymorphism
# --------------------------------------------------------------

from abc import ABC, abstractmethod

class Service(ABC):   # Abstraction
    @abstractmethod
    def show_details(self):
        pass


# --------------------------------------------------------------
# 5. BASE CLASS + INHERITANCE (Transport)
# --------------------------------------------------------------

class TransportService(Service):
    def __init__(self, service_name, price):
        self.service_name = service_name
        self.price = price

    def show_details(self):
        print(f"{self.service_name} Service | Price: ₹{self.price}")


# --------------------------------------------------------------
# 6. POLYMORPHISM (Different transport types)
# --------------------------------------------------------------

class Bus(TransportService):
    def show_details(self):
        print(f"Bus Ticket Price: ₹{self.price}")


class Metro(TransportService):
    def show_details(self):
        print(f"Metro Token Price: ₹{self.price}")


# --------------------------------------------------------------
# 7. ENCAPSULATION (Private attribute)
# --------------------------------------------------------------

class ElectricityBill(Service):
    def __init__(self, units):
        self.__rate = 6.5              # private
        self.units = units

    def show_details(self):
        bill = calculate_bill(self.units, self.__rate)
        print(f"Electricity Bill for {self.units} units = ₹{bill}")


# --------------------------------------------------------------
# 8. MAIN CLASS USING OBJECTS + CONDITIONALS + LOOPS
# --------------------------------------------------------------

class SmartCity:
    def __init__(self, user):
        self.user = user
        self.history = []  # using list

    def show_menu(self):
        print("\n--- MAIN MENU ---")
        print("1. Bus Service")
        print("2. Metro Service")
        print("3. Electricity Bill")
        print("4. Show History")
        print("5. Exit")

    def use_service(self, choice):
        if choice == 1:
            bus = Bus("City Bus", 20)
            bus.show_details()
            self.history.append("Used Bus Service")

        elif choice == 2:
            metro = Metro("Metro Rail", 40)
            metro.show_details()
            self.history.append("Used Metro Service")

        elif choice == 3:
            units = int(input("Enter electricity units: "))
            eb = ElectricityBill(units)
            eb.show_details()
            self.history.append("Checked Electricity Bill")

        elif choice == 4:
            print("\nService Usage History:")
            for item in self.history:
                print("-", item)

        elif choice == 5:
            print("Thank you for using Smart City Services!")
            return False

        return True


# --------------------------------------------------------------
# 9. RUNNING THE WHOLE SYSTEM (while loop)
# --------------------------------------------------------------

system = SmartCity(user_name)

running = True
while running:
    system.show_menu()
    user_choice = int(input("Enter choice: "))
    running = system.use_service(user_choice)

print("\nProgram Ended Successfully.")
