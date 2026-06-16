

#replacing negative numbers with zero

lst = [1,-3,5,-6,2,-8]

replaces_lst = [ 0 if x<0 else x for x in lst ]
print("Replaced lst: ", replaces_lst)