import random
from logging import NullHandler

import get_location
import check_location
# Name of Game
GN = "null"

# Total Attempts
totalA= 5

# Used attempts
usedA = 0

# Is Treasure Found
found = False

# Create attempts_history with five storage positions initialized to zero
attempts_history = [0,0,0,0,0]

# Where the treasure is hidden
hidingPlace = random.randint(1,20)
# print("Test:",hidingPlace)

#Introduction information
print("Welcome to the Treasure Hunt Game!")
print("Find the hidden treasure between 1 and 20")


try:
    while(usedA < totalA):

        choice = get_location.get_location(attempts_history, usedA)

        distance = 1
        if isinstance(choice,int):
            if (choice < 1 or choice > 20):
                print("You are", abs(choice - 20), "off")

            else:
                distance = check_location.check_location(hidingPlace, choice)
                usedA += 1
        if (distance == 0):
            found = True
            break
        attempts_history[usedA-1] = choice
        print("Remaining attempts:",totalA-usedA)
        print("")
    if(found):
        print("Congratulations! You found the treasure!")
        print("It took you",usedA,"attempts")
    else:
        print("Game Over")
        print("It was at",hidingPlace)

finally:
    #Ending Text and Statistics
    print("GAME STATISTICS")
    print("Total attempts allowed: 5")
    print("Total attempts used:",totalA)
    print("Unused attempts:",totalA-usedA)
    print("Percentage used: ",((usedA/totalA)*100),"%")
    print("Thank you for playing")

