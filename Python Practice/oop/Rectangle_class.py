#Class of Rectagle to find area and perimeter of it.
class Rectangle:
    
    def __init__(self, length, width):  #constructor
        self.length=length
        self.width=width
        
    def Area(self):               #method for finding an area
        return self.length*self.width
    
    def Perimeter(self):           #method for finding a perimeter
        return 2*(self.length+self.width)
    

A1=Rectangle(10,5)     #Object of class with arguments

#Resultant area and perimeter
print("Area of Rectangle: ", A1.Area())
print("Perimeter of Rectangle: ", A1.Perimeter())