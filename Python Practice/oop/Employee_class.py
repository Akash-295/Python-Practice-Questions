
#class for display a employee increament in salary
class Employee:
    def __init__(self, name, salary):
        self.name=name
        self.salary=salary
        
    def Increament(self, persentage):   #method/function for increasing salary
        increament=self.salary*(persentage/100)
        print("Increamented Salary: ", increament)
        self.salary+=increament
        # return self.salary + (self.salary/100) * increament
E1=Employee('Moon', 20000)
E1.Increament(10)

print("Final Salary: ", E1.salary)