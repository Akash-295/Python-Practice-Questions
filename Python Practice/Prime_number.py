
#defining a function
def is_prime(n):
    if n<=1:
        return False
    
    for i in range(2, int((n**0.5)+1)):
        if n%i==0:
            return False

    return True
        
#main Program
num=int(input("Enter the number: "))

if is_prime(num):
    print(f"{num} is Prime Number.")
else:
    print(f"{num} is Not a prime number.")