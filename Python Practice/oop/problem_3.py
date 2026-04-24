#Encapsulation     
#making a class of car. 

class Car:
    def __init__(self, brand, model):
        self.__brand=brand
        self.__model=model
        
    def get_brand(self):
        return self.__brand +"!"
        
    def full_name(self):
        return f'{self.__brand} {self.__model}'
    
class ElectricCar(Car):
    def __init__(self, brand, model, battery_size):
        super().__init__(brand, model)  #super() is used to previous details
        self.battery_size=battery_size
    
my_tesla = ElectricCar("Tesla", "Model S", "85KWh")
print(my_tesla.get_brand())
        
