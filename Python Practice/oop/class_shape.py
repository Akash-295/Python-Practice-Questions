#making a class of shape and override the method area 
class shape:
    def area(self):
        print("area of the shape.")
        
class square(shape):               #class of square inherit from the shape
    def __init__(self, side):   #constructor
        self.side=side
        
    def area(self):    #method area for the square
        return self.side*self.side
    
class triangle(shape):    #class of triangle inherit from the shape
    def __init__(self, base, height):   #constructor
        self.base=base
        self.height=height
        
    def area(self):    #Method area for the triangle
        return 0.5*self.base*self.height
    
#method call and object making
s1=shape()
Sqr=square(5)
Tri=triangle(5, 8)

print("Area of the Square: ", Sqr.area())
print("Area of the Triangle: ", Tri.area())