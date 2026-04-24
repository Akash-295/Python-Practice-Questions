#making a class of Student info with name, rollno, and marks with
#suitable methode for accessing it.

class Student:
    name="paratha"
    rollNo = 101
    Marks = 75
    
    def get_info(self, name, rollNo, Marks):
        self.name=name
        self.rollNo=rollNo
        self.Marks=Marks
        
    def display_info(self):
        print("student name: ", self.name)
        print("student roll No.: ", self.rollNo)
        print("student Marks: ", self.Marks)
        
s1=Student()
s1.display_info()
        