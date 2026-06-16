

#creating a lambda to check odd even 

number=lambda x: "even" if x%2==0 else "Odd"
print(number(111))

#or 

numbers = [2,5,3,6,7,4,]
odd_even = filter(lambda x: "even" if x%2==0 else "odd", numbers)
print(list(odd_even))