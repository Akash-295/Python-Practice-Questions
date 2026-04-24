
#making a class for vlidate a password
class user:
    def __init__(self,):        #constructor
        self.__password=None
        
    def set_Password(self, password):     #using setter method we set a password
        if (len(password)>=6):
            self.__password=password
            print("password set successfully.")
        else:
            print("password must have at least 6 characters.")
            
    def validate_password(self, password):  #method for validating a password

        if self.__password==password:
            return True
        else:
            return False
    #user's password
my_password=input("Enter the password: ")
#method call and object 
user1=user()
user1.set_Password(my_password)
print("validate Password: ",user1.validate_password(my_password))