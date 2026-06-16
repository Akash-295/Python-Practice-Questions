
#using reduce to find the sum of list

from functools import reduce

numbers=[1,2,3,4,5]

sum_of_num=reduce(lambda a,b: a+b, numbers)
print("Sum of the list: ", sum_of_num)