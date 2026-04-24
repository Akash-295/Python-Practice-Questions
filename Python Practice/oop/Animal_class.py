#class Animal that follows inheritance.
class Animal:  
    def sound(self):   #method for class Animal
        print("animal makes sound")
        
class Dog(Animal):  #mthod for Dog
    def sound(self):
        print("dog barks")
    
class Cat(Animal):  #method for Cat
    def sound(self):
        print("cat can meow")
    
a=Animal()    #object making & method call
b=Dog()
c=Cat()

print(a.sound())
print(b.sound())
print(c.sound())