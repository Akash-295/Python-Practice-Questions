#difine a function

def sum_of_digit(num):
    total=0
    
    while num>0:
        digit=num%10
        total=total+digit
        num=num//10
        
    return total

#main program
n=int(input("enter the number: "))

outcome=sum_of_digit(n)
print(f"the sum of the digits of number {n} is {outcome}")        