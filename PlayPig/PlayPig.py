#PlayPig.py


"""This prgoram is the game of pig. 
A player rolls 2 dice and adds their total. 
If the player gets 2 sixes, then they recieve double the sum and get 24 points.
You keep rolling until you get a total over 100. 
Except if you roll a total of 2 (1 and 1), game over."""

import random

def roll_2_dice():
    die1 = random.randrange(1, 7)
    die2 = random.randrange(1, 7)
    if die1 == 6 and die2 == 6:
        print(f"You rolled a {die1} and a {die2}. Double sixes! Points earned: {2 * (die1 + die2)}")
        return 24
    elif die1 + die2 == 2:
        
        print("You rolled a 1 and a 1. You lose!")
        return 2
    else: 
        print(f"You rolled a {die1} and a {die2}. Points earned: {die1 + die2}")
        return die1 + die2

def playpig():
    
    turn = input("Press ENTER to roll or type STOP:")
    turn = turn.upper()
    if turn == "STOP":
        
        print("You did not reach 100. You lose!")
        return "Did not win."
        
    total = 0
    dice_total = []
    while total < 100:
            
        roll = roll_2_dice()    
        if roll == 2:
            break
        
        dice_total += [roll]
        total += roll
        
        print(f"Your total is {total}")
        
        if total >= 100:
            print()
            
            break
        
        turn = input("Press ENTER or type STOP:")
        turn = turn.upper()
        if turn == "STOP":
            print("You did not reach 100. You lose!")
            print()
            return "Did not win."
        
        
            
    if total >= 100:
        return dice_total
        
    else:
        return "Did not win."

print("Welcome to Playpig!")
player = int(input("How many players:"))

ptot = 0


sumname = []

for number in range(player):
    name = input(f"Enter player {ptot + 1} name:")
    name = name.upper()
    sumname += [name]
    ptot += 1

print()

outcome1 = []
num2 = 0
for counter in range(player):
    print(f"{sumname[num2]}, it's your turn!")
    outcome = playpig()
    print()
    if outcome == "Did not win.":
        outcome = list(range(100))
    outcome1 += [outcome]
    num2 += 1


print()
print()    
print("RESULTS:")
    
num3 = 0 
for counter in range(player):
    if outcome1[num3] == list(range(100)):
        print(f"{sumname[num3]}: Did not win" )
    else:
        print(f"{sumname[num3]}: {outcome1[num3]}")
    num3 += 1

        
num4 = 0  
winner_list = []  
for counter in range(len(sumname)):  
    winner_list += [len(outcome1[counter])]
    
    
winner = min(winner_list)

winner_name = winner_list.index(winner)

print(f"The winner is {sumname[winner_name]} in {winner} rolls!")
        
    
    
    

   
    

    
    
    
    
    
    
    
    
    
    