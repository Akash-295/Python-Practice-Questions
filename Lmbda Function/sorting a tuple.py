
#Sorting a list of tuple by 2nd value

lst = [('apple',4), ('papaya', 6), ('mango',2)]

lst.sort(key=lambda x: x[1])
print("sorted List by 2nd value: ",lst)