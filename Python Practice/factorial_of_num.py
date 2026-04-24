#function to find factorial of a number

def factorial(n):
    if n==0 or n==1:
        return 1
    else:
        return n*factorial(n-1)
    
num=int(input("enter the number: "))
if num<0:
    print("enter the positive number.")
else:
    print(f"factorial of a {num} is {factorial(num)}")