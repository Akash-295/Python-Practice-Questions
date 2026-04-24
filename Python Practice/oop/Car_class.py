
#making a class of car that print a car started
class Car:
    def __init__(self, brand, model, year):  #constructor 
        self.brand=brand
        self.model=model
        self.year=year
    
    def start(self):      #method to start car
        return "Car Started"
    
car=Car('Tata', 'Siera', 2025) #print car details
print(car.start())  
