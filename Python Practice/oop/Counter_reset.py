#making a class to count and reset
class Counter:
    def __init__(self):  #constructor
        self.counter=0
        
    def increament(self):  #method for increament in counter
        self.counter+=1
        
    def decreament(self):   #method for decreament in counter
        self.counter-=1
        
    def reset(self):    #method to reset the counter
        self.counter=0
        
c1=Counter()
c1.increament()
c1.increament()
c1.increament()
c1.increament()
c1.increament()
c1.decreament()

print("Before reset: ", c1.counter )
c1.reset()
print("after reset: ", c1.counter)