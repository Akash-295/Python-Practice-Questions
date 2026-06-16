
#use filter to keep positive numbers 

numbers = [1,2,-3,4,5,-6,-7,8,-9]

positive = filter(lambda x: x>0, numbers)
print("Positive Numbers: ", list(positive))