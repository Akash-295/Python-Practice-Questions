#importing date time module

from datetime import date

#making a class for calculating a person's current age.

class Person:
    def __init__(self, name, birth_year):  #constructor
        self.name=name
        self.birth_year=birth_year
    
    def age_calculate(self):        #method/function to calculate current age.
        current_year= date.today().year
        return current_year - self.birth_year
    
P1=Person("Algebra", 2006)    #object Attributes
print("name:", P1.name)
print("Current age: ", P1.age_calculate())