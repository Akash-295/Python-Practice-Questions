
#flattening a matrix

matrix = [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]

flat_mat=[x for row in matrix for x in row]
print("Flatten Matrix: ", flat_mat)