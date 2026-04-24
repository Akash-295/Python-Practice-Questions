#making a class that use magic or dunder method to add objects
class Numbers:
    def __init__(self, x):   #constructor
        self.x=x
        
    def __add__(self, y):  #constructor
        return self.x + y.x
    
#making an object and calling the methods
N1=Numbers(3)
N2=Numbers(5)

# result=N1 + N2
# print(result)
print(Numbers.__add__(N1, N2))
print(N1.__add__(N2))