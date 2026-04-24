class Light:
    
    def __init__(self):
        self.state="OFF"
        
    def Turn_on(self):
        self.state="ON"
        print("Light turn 'ON'")
    
    def Turn_off(self):
        self.state="OFF"
        print("Light turn 'OFF'")
        
light=Light()
light.Turn_on()
light.Turn_off()
