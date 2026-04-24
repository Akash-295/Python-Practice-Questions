#making a class to show points using dunder method(__str__())
class Point:
    def __init__(self, x, y): #constructor that have two points
        self.x=x
        self.y=y
        
    def __str__(self):  #__str__() method or dunder method
        return f"the given points are {self.x} and {self.y}"
    
#method call and object making 
my_point=Point(5,7)

#simply calling and printing an object
print(my_point)

#printing an object with __str__() method
print(str(my_point))