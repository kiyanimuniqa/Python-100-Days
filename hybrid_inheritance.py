# 1. Base Class (Top parent)
class Vehicle:
    def move(self):
        print("Vehicle moves")

# 2. Hierarchical Inheritance (Two classes inherit from Vehicle)
class Car(Vehicle):
    def drive(self):
        print("Car drives on road")

class Boat(Vehicle):
    def sail(self):
        print("Boat sails on water")

# 3. Multiple Inheritance (Inherits from both Car and Boat)
class AmphibiousVehicle(Car, Boat):
    def both(self):
        print("Can do both!")

# Create an object of the final child class
av = AmphibiousVehicle()

av.move()   # From Vehicle
av.drive()  # From Car
av.sail()   # From Boat
av.both()   # From AmphibiousVehicle

