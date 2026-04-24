#method that store the model and ram of the laptop that is upgradable
class Laptop:
    def __init__(self, brand, ram): #constructor that have brand and ram
        self.brand=brand
        self.ram=ram
        
    def Increase_Ram(self, increase): #method that upgrade the ram 
        if increase>0:
            self.ram+=increase
            return f"Laptop Model: {self.brand} and Current RAM: {self.ram}"
        else:
            return "Ram is not sufficient"

#method calling and object making 
pc=Laptop('Asus', 8)
print(pc.Increase_Ram(8))