#importing module
import random

#making options 
choices=['rock', 'paper', 'scissors']

#taking users input
player=input("Enter Your Move: ").lower()

#generating coputer's move using random module
computer=random.choice(choices)

# now, using conditional statements for clarify the game.
if(player==computer):
    print(f"Player chose {player}and computer chose {computer}, It's Drow.")

elif(player=='rock' and computer=='scissors'):
    print(f'You Win, you chose {player} and computer chose {computer}.')

elif(player=='paper' and computer=='stone'):
    print(f'You Win, you chose {player} and computer chose {computer}.')
    
elif(player=='scissors' and computer=='paper'):
    print(f'You Win, you chose {player} and computer chose {computer}.')
    
elif player in choices:
    print(f'You lose, you chose {player} and computer chose {computer}')
    
    #if, user input a invalid move
else:
    print(f'Invalid Move.')
