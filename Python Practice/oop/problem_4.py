#Polymorphism, static method, property decorator 
#making a class of car. 

class Car:
    total_car=0
    def __init__(self, brand, model):
        self.__brand=brand
        self.__model=model
        Car.total_car+=1
        
    def get_brand(self):
        return self.__brand +"!"
        
    def full_name(self):
        return f'{self.__brand} {self.__model}'
    
    def fule_type(self):
        return "Petrol or Diesel"
    
    @staticmethod             #static method
    def general_description():
        return "Cars are means of transport."
    
    @property                   #property decorator 
    def model(self):
        return self.__model
    
class ElectricCar(Car):
    def __init__(self, brand, model, battery_size):
        super().__init__(brand, model)  #super() is used to previous details
        self.battery_size=battery_size
    
    def fule_type(self):
        return "Electric"
    
my_tesla = ElectricCar("Tesla", "Model S", "85KWh")

# print(isinstance(my_tesla, Car))
# print(isinstance(my_tesla, ElectricCar))

# my_car = Car("Tata", "Safari")
# my_car.__model="City"
# print(my_car.model)
# print(my_car.general_description())
        
# print(Car.total_car)


class Battery:
    def battery_Info(self):
        return 'this is battery.'

class Engine:
    def engine_info(self):
        return "this is Engine."

class ElectricCarTwo(Battery, Engine, Car):
    pass


my_new_Tesla=ElectricCarTwo("Tesla", "Model S")
print(my_new_Tesla.engine_info())
print(my_new_Tesla.battery_Info())