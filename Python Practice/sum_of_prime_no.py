def prime_num(num):
    if num<=1:
        return False
    else:
        for i in range(2, int(num**0.5)+1):
            if num%i==0:
                return False
        return True
    
def sum_of_prime(n):
    sum=0
    for num in range(2,n+1):
        if prime_num(num):
            sum+=num
            
    return sum 
    
number=20
print("sum of prime numbers till n : ", sum_of_prime(number))