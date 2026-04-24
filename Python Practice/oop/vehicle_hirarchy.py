#making a classes that are inherited the same class
class vehicle:
    def vehicles(self):
        return "Different types of vehicle."
    
    #classes for showing a fuel type of the vehicle
class Bike(vehicle):       #class Bike
    def fuel_type(self):
        return "Petrol"

#class car
class Car(vehicle):
    def fuel_type(self):
        return'Diesel'

#object making and method call
V1=vehicle()
B1=Bike()
C1=Car()

print(V1.vehicles())
print("Fule Type of Bike: ", B1.fuel_type())
print("Fule type of Car: ", C1.fuel_type())
