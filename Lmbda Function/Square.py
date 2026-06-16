
#creating a lambda squaring a numbers 

square = lambda x: x*x
print("Square of single Number:", square(5))

#or

numbers = [1,2,4,5,6,7]

num_square=map(lambda x:x*x, numbers)
print("Square of Numbers:", list(num_square))