#making a class that increase and decrease the speed of the fan.
class Fan:
    def __init__(self, speed):  #constructor that have initial speed of fan is 0
        self.speed=speed
        
    def Increase_speed(self):  #method that increase speed by 1
        self.speed+=1
        return self.speed
    
    def Decrease_speed(self):  #method that decrease speed by 1
        if self.speed>0:
            self.speed-=1
            return self.speed
        else:
            return "Fan is already stoped"
    
fan=Fan(-1)
print(fan.Increase_speed())
print(fan.Decrease_speed())