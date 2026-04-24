#making a class that show the mobile brand and model 
class Mobile:
    
    def __init__(self, brand, model): #constructor with attribute brand and model
        self.brand=brand
        self.model=model
        
    def show_detail(self): # method to show Mobile details 
        
        return f"Mobile Brand: {self.brand} and Mobile Model: {self.model}"
    
#method calling and object making 
phone=Mobile("SAMSUNG", "S25 Ultra")
print(phone.show_detail())