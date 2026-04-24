#making a different classes to perform polimorphism
class add:   #add class
    def calculate(self, a, b):
        return a+b
    
class multiply:  #multiply class
    def calculate(self, a, b):
        return a*b

class devide:   #devide class
    def calculate(self, a, b):
        return a/b
    
results=[add(), multiply(), devide()]    #storing a each class in one list or object

for i in results:    #iterating a each class with the for loop
    print(i.calculate(12, 6))