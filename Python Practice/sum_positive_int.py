#sum of positive integers in a list using loop

integers=[12, 5, 24, 8, -3, 1, -23, -6]

sum=0

for i in integers:
    if i>0:
        sum+=i
print(sum)