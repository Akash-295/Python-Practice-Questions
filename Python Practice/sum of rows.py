#making a program to find the sum of each row 
matrix=[[1,2,3],[4,5,6],[7,8,9]]
row_sums=[ ]
for row in matrix:
    row_sums.append(sum(row))
print(row_sums)