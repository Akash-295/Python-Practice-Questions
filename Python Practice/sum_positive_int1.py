#sum of positive integers in a list using a function

def sum_positive_integers(integers):
    total=0
    for i in integers:
        if i>0:
            total+=i
    return total

integers = [12, 5, 24, 8, -3, 1, -23, -6]

result = sum_positive_integers(integers)
print(result)
