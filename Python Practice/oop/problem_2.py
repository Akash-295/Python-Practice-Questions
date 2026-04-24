#inheritance  
     
#making a class of car. 

class Car:
    def __init__(self, brand, model):
        self.brand=brand
        self.model=model
        
    def full_name(self):
        return f'{self.brand} {self.model}'
    
class ElectricCar(Car):
    def __init__(self, brand, model, battery_size):
        super().__init__(brand, model)  #super() is used to previous details
        self.battery_size=battery_size
    
my_tesla = ElectricCar("Tesla", "Model S", "85KWh")
print(my_tesla.full_name())
        
