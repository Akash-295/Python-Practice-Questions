
#find the largest number using reduce.
from functools import reduce

numbers = [2,4,6,3,8,5]

largest=reduce(lambda a,b: a if a>b else b, numbers)
print("largest Number: ", largest)