class Calculate:
    def __init__(self, a, b):
        self.a=a
        self.b=b
        
    def add(self):
        return self.a+self.b
    
    def mul(self):
        return self.a*self.b
    
    def divide(self):
        if self.b==0:
            return "numerator can't be zero."
        else:
            return self.a/self.b
    
    def modulo(self):
        if self.b==0:
            return "numerator can't be zero."
        else:
            return self.a%self.b
    
    def floorDivision(self):
        if self.b==0:
            return "numerator can't be zero."
        else:
            return self.a//self.b
    
a=int(input("enter the first number: "))
b=int(input("enter the second number: "))

cal=Calculate(a,b)

print("Addition: ", cal.add())
print("Multiply: ", cal.mul())
print("Division: ", cal.divide())
print("Modulo: ", cal.modulo())
print("Floor Division: ", cal.floorDivision())