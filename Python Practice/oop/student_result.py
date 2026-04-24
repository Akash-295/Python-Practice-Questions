class Student:
    def __init__(self, name, Marks):
        self.name=name
        self.Marks=Marks
        
    def is_pass(self):
        if self.Marks>=45:
            return 'Pass'
            
        else:
            return 'Fail'
            
result=Student('ram', 46)
print(result.is_pass())