
#using map() cube the numbers 

numbers = [1,2,3,4,5,6]

num_cube=map(lambda x: x**3, numbers)
print("Cube of Numbers :", list(num_cube))