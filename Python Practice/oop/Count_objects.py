#making an class that counts the number of objects 
class Object:
    count=0   #class variable
    
    def __init__(self):  #constructor 
        Object.count+=1   #class variable increament that count object 
        
#making an object 
obj1=Object()
obj2=Object()
obj3=Object()
obj4=Object()

print("Number of objects: ", Object.count)  #printing an object count 