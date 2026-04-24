import random

search=random.randint(0,100)
guess_count=0
max_count=10

print("welcome to the number gussing game.")
print(f"You have maximum {max_count} chances to find a right Number.")

while(guess_count<max_count):
    
    guess=int(input("Enter your guess: "))
    
    guess_count+=1
    
    if(guess<search):
        print("your guess is very low.")
        
    elif(guess>search):
        print("your guess is very high.")
        
    else:
        print("Congratulations, You guess the write Number.")
        
        print(f"The number of guesses are : {guess_count}")
        break

else:
    print(f"\nSorry, You Lost the Game.")
    print(f"You don't have enough chances to guess.")