# Program to print fibonacci series up to n terms 

def fibonacci_series(n):
    a, b =0, 1
    
    for _ in range(n):
        print(a, end=" ")
        a, b = b, a+b 
        
num = int(input("Enter the number of terms:  "))
print(f"Fibonacci series up to {num} terms:")
fibonacci_series(num)
        