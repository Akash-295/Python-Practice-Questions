def missing_num(lst):
    for i in range(1,9):
        if i not in lst:
            return i 

num=[1,2,3,5,6,7,8]
print(f"missing number is {missing_num(num)}")