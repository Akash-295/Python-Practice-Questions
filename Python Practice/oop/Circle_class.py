
#class for find the area and circumference of the circle.
class Circle:
    pi=3.1428       #class Variable
    
    def __init__(self, radius):   #defining a constructor
        self.radius=radius
        
    def area(self):                 #method/function for area of the circle
        return Circle.pi*self.radius*self.radius   
    
    def circumference(self):        #method/function for circumference 
        return 2*Circle.pi*self.radius
    
    #method call
C1=Circle(10)
print("Area of the Circle: ", C1.area())
print("Circumference of the Circle: ", C1.circumference())